"""Build the initial editable handout. Manual Word edits take precedence afterwards.

Run with Python plus python-docx and Pillow. This is an authoring tool, not
part of the Raspberry Pi application. Diagrams are drawn locally with Pillow.
"""

from pathlib import Path
import tempfile

from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor
from PIL import Image, ImageDraw, ImageFont

LAB = Path(__file__).resolve().parents[1]
OUTPUT = LAB / "Lab3_Integrating_AI_Models_into_SCADE_Based_Systems.docx"
doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Inches(8.27), Inches(11.69)
sec.top_margin = sec.bottom_margin = Inches(0.7)
sec.left_margin = sec.right_margin = Inches(0.75)
styles = doc.styles
for name in ("Normal", "Body Text", "List Bullet", "List Number"):
    styles[name].font.name = "Arial"
    styles[name].font.size = Pt(10.5)
    styles[name].paragraph_format.space_after = Pt(7)
    styles[name].paragraph_format.line_spacing = 1.12
for name, size in (("Title", 23), ("Heading 1", 17), ("Heading 2", 12)):
    styles[name].font.name = "Arial"
    styles[name].font.size = Pt(size)
    styles[name].font.color.rgb = RGBColor(0, 0, 0)
    styles[name].paragraph_format.space_before = Pt(12)
    styles[name].paragraph_format.space_after = Pt(9)
    styles[name].paragraph_format.keep_with_next = True
code_style = styles.add_style("Code", 1)
code_style.font.name = "Courier New"
code_style.font.size = Pt(8.5)
code_style.paragraph_format.space_after = Pt(1)
code_style.paragraph_format.line_spacing = 1.0
code_style.paragraph_format.keep_with_next = False
styles["Subtitle"].font.name = "Arial"
styles["Subtitle"].font.size = Pt(12)
styles["Subtitle"].font.color.rgb = RGBColor(70, 70, 70)
styles["Caption"].font.name = "Arial"
styles["Caption"].font.size = Pt(9)
styles["Caption"].font.color.rgb = RGBColor(70, 70, 70)
styles["Caption"].font.bold = False
# The runtime's default template contains a decorative Title border.
for border in list(styles.element.iter(qn("w:pBdr"))):
    border.getparent().remove(border)
footer = sec.footer.paragraphs[0]
footer.alignment = 2
footer.add_run("Laboratory 3  |  ").font.size = Pt(8)
field = OxmlElement("w:fldSimple")
field.set(qn("w:instr"), "PAGE")
footer._p.append(field)
doc.core_properties.title = "Integrating AI Models into SCADE-Based Systems"
doc.core_properties.subject = "Laboratory 3 graphical supervisor and Raspberry Pi integration"
doc.core_properties.author = "SCADE Lab Portfolio"


def p(text, style=None):
    return doc.add_paragraph(text, style)


def h(text):
    return doc.add_heading(text, 2)


def chapter(text):
    doc.add_page_break()
    doc.add_heading(text, 1)


def bullets(items):
    for text in items:
        p(text, "List Bullet")


def steps(items):
    for index, text in enumerate(items, 1):
        p(f"{index}. {text}")


def code(text):
    lines = text.strip("\n").splitlines()
    for index, line in enumerate(lines):
        para = p(line or " ", "Code")
        # Keep small command groups together; allow long excerpts to paginate.
        para.paragraph_format.keep_with_next = index < len(lines) - 1 and len(lines) < 14
    p("").paragraph_format.space_after = Pt(1)


def table(headers, rows, widths=None, size=9):
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    if widths:
        for col, width in zip(t.columns, widths):
            col.width = Inches(width)
    for c, text in zip(t.rows[0].cells, headers):
        c.text = text
    repeat = OxmlElement("w:tblHeader")
    t.rows[0]._tr.get_or_add_trPr().append(repeat)
    for row in rows:
        for c, text in zip(t.add_row().cells, row):
            c.text = str(text)
    for ri, row in enumerate(t.rows):
        no_split = OxmlElement("w:cantSplit")
        row._tr.get_or_add_trPr().append(no_split)
        for ci, cell in enumerate(row.cells):
            if widths:
                cell.width = Inches(widths[ci])
            cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
            tcpr = cell._tc.get_or_add_tcPr()
            shading = OxmlElement("w:shd")
            shading.set(qn("w:fill"), "E2E8EF" if ri == 0 else ("F4F6F8" if ri % 2 == 0 else "FFFFFF"))
            tcpr.append(shading)
            margins = OxmlElement("w:tcMar")
            for side in ("top", "left", "bottom", "right"):
                element = OxmlElement(f"w:{side}")
                element.set(qn("w:w"), "85")
                element.set(qn("w:type"), "dxa")
                margins.append(element)
            tcpr.append(margins)
            borders = OxmlElement("w:tcBorders")
            for side in ("top", "left", "bottom", "right"):
                element = OxmlElement(f"w:{side}")
                element.set(qn("w:val"), "single")
                element.set(qn("w:sz"), "4")
                element.set(qn("w:color"), "CBD3DC")
                borders.append(element)
            tcpr.append(borders)
            for para in cell.paragraphs:
                para.paragraph_format.space_after = Pt(2)
                para.paragraph_format.line_spacing = 1.05
                for run in para.runs:
                    run.font.size = Pt(size)
                    run.font.bold = ri == 0
    p("").paragraph_format.space_after = Pt(1)
    return t


def diagram(path, kind):
    im = Image.new("RGB", (1600, 730), "white")
    draw = ImageDraw.Draw(im)
    font_path = Path("/System/Library/Fonts/Supplemental/Arial.ttf")
    font = ImageFont.truetype(str(font_path) if font_path.exists() else "DejaVuSans.ttf", 28)
    small = ImageFont.truetype(str(font_path) if font_path.exists() else "DejaVuSans.ttf", 23)

    def box(x, y, w, height, text):
        draw.rounded_rectangle((x, y, x + w, y + height), radius=12, fill="#f0f3f6", outline="#253b50", width=3)
        bounds = draw.multiline_textbbox((0, 0), text, font=font, spacing=8, align="center")
        draw.multiline_text((x + (w - bounds[2] + bounds[0]) / 2,
                             y + (height - bounds[3] + bounds[1]) / 2 - bounds[1]), text,
                            font=font, fill="#152a3a", spacing=8, align="center")

    def arrow(points, label=None, labelxy=None):
        draw.line(points, fill="#355675", width=4)
        x, y = points[-1]
        px, py = points[-2]
        if x != px:
            direction = 1 if x > px else -1
            draw.polygon([(x, y), (x - direction * 16, y - 9), (x - direction * 16, y + 9)], fill="#355675")
        else:
            direction = 1 if y > py else -1
            draw.polygon([(x, y), (x - 9, y - direction * 16), (x + 9, y - direction * 16)], fill="#355675")
        if label:
            draw.text(labelxy, label, font=small, fill="#152a3a")

    if kind == "architecture":
        box(40, 100, 350, 150, "Python console\nEnter requests")
        box(570, 90, 460, 170, "SCADE supervisor\nState and result policy")
        box(1150, 90, 400, 170, "Python display\nAccepted or inconclusive")
        box(280, 445, 410, 180, "Worker process\nWAV to spectrogram")
        box(850, 445, 560, 180, "Generated C models\nCNN then truncated ResNet50")
        arrow([(390, 175), (570, 175)], "request", (415, 130))
        arrow([(1030, 175), (1150, 175)])
        arrow([(650, 260), (650, 350), (480, 350), (480, 445)], "start_analysis", (325, 300))
        arrow([(690, 535), (850, 535)], "tensors", (725, 485))
        arrow([(1130, 445), (1130, 330), (935, 330), (935, 260)], "scores and status", (1155, 335))
        draw.text((40, 675), "Supervisor ticks continue while the isolated worker runs. One request at a time.", font=small, fill="#152a3a")
    else:
        box(30, 250, 230, 120, "IDLE")
        box(380, 250, 260, 120, "STARTING")
        box(770, 250, 260, 120, "WAITING")
        box(1210, 50, 350, 120, "ACCEPTED")
        box(1210, 280, 350, 120, "DISAGREEMENT")
        box(1210, 510, 350, 120, "ERROR")
        arrow([(260, 310), (380, 310)], "request\nweak", (280, 230))
        arrow([(640, 310), (770, 310)], "true\nweak", (680, 230))
        arrow([(1030, 285), (1100, 285), (1100, 110), (1210, 110)], "valid and same", (1030, 35))
        arrow([(1030, 340), (1210, 340)], "valid and\ndifferent", (1120, 415))
        arrow([(1030, 360), (1100, 360), (1100, 570), (1210, 570)], "fault or invalid", (1035, 650))
        draw.text((40, 70), "Terminal decisions are strong transitions from WAITING.", font=font, fill="#152a3a")
        draw.text((40, 535), "reset: every state to IDLE, highest priority", font=font, fill="#152a3a")
        draw.text((40, 590), "acknowledge: terminal states to IDLE", font=font, fill="#152a3a")
        draw.text((40, 675), "Overview only. The transition table specifies every guard, kind and priority.", font=small, fill="#152a3a")
    im.save(path)


p("Laboratory 3", "Subtitle")
doc.add_heading("Integrating AI Models into SCADE-Based Systems", 0)
p("In this laboratory, we continue the heart-sound classification application developed in Laboratory 2. We are going to keep WAV loading and preprocessing in Python, run the two previously exported neural networks in C, and build a deterministic supervisor directly in the SCADE One graphical editor.")
p("The supervisor will decide when an analysis may start, whether the returned scores are valid, whether the two models agree, and which result the application may display. We will first simulate these decisions using controlled inputs, then connect the generated supervisor to the Raspberry Pi application.")
h("Learning outcomes")
bullets([
    "Define a small typed interface between AI inference and deterministic control logic.",
    "Build score validation and model comparison with graphical blocks and connections.",
    "Build and simulate an automaton with explicit request, result, disagreement and error behavior.",
    "Generate and compile a stateful supervisor, then call it from Python alongside the two C neural networks.",
    "Inject faults, inspect cycle traces, and measure the application on a Raspberry Pi 3 Model B with 1 GB RAM.",
])
h("Starting point")
p("Use cnn_70_10_20_KT_7_convs and resnet50_murmur_detection from Laboratory 2. The latter is the truncated ResNet50 model ending at its retained early residual block and classification head. We will use the exported float32 candidates, with Normal = 0 and Murmur = 1, and configure the shared decision threshold in config.py. The initial setting THRESHOLD = 0.5 is editable; the SCADE operators receive it as an input.")
p("Training, the neural-network importer and its Windows code-generation work are already complete. This laboratory adds a new SCADE control model. No model is retrained. The current task is an educational integration prototype; agreement and deterministic control do not establish clinical validity or a certified medical system.")
p("Work in src/SCADE_AI_labs/lab3. Its raspberry_pi directory contains an independent implementation. Do not edit or run the earlier Lab 2 Raspberry Pi application to complete this laboratory. Copy a dataset WAV manually into the new recording directory when you reach the deployment exercise.")

chapter("1 AI inference and deterministic supervision")
p("A trained classifier and a supervisor answer different questions. The classifier estimates a score from the recording. The supervisor decides whether the application is allowed to use that score at the current stage of the request. A reproducible inference calculation can still make a wrong prediction, so deterministic execution alone does not establish correctness of the classification.")
h("A score needs a communication contract")
p("Our models return one float32 sigmoid score each. A score greater than or equal to the threshold input indicates Murmur; a smaller score indicates Normal. A usable response must belong to the current request, arrive before the deadline, contain both scores and pass the numeric checks. A score is not automatically a calibrated probability.")
p("The pair_ready flag means that both native calls returned and the payload is available. It does not mean that SCADE has accepted the scores. Keep availability and validity separate: pair_ready is an input from Python, whereas result_valid is an output from the supervisor.")
h("Comparing two models")
p("For this exercise, the policy accepts a result only when both scores and threshold lie in [0, 1] and both threshold decisions are equal. We do not average scores or select whichever model is more confident. For example, with threshold = 0.5, scores 0.20 and 0.80 produce DISAGREEMENT, with class_id = -1 and result_valid = false. The application asks for review of the recording.")
p("Two agreeing models can share the same errors because they use related data and the same recording pipeline. This comparison illustrates an explicit arbitration policy. It does not prove that the models are independent or that their agreement improves accuracy.")
h("Wrappers and external calls")
table(["Technique", "Role in this laboratory"], [
    ("Python wrapper around C", "ctypes translates Python calls and tensors into the generated C interface. Lab 3 uses a small handwritten adapter for the two stateless network roots and an exported PyScadeOne proxy for the stateful supervisor."),
    ("External C call from a SCADE model", "An alternative architecture can declare an imported operator and supply a matching C implementation. Its interface, state, timing and linking must be defined. This is an extension, not an additional dependency of the main exercise."),
    ("Python orchestration", "The implemented path coordinates native supervisor cycles and an isolated inference worker. No Python function is called from inside the SCADE model."),
], [1.65, 5.12])

chapter("2 Application architecture and execution")
with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "architecture.png"
    diagram(path, "architecture")
    doc.add_picture(str(path), width=Inches(6.7))
p("Figure 1. The supervisor owns the decision policy. Python transports requests, scores and worker status.", "Caption")
p("The parent Python process runs the generated supervisor approximately every 100 ms while analysis is active. Its console prompt is blocking only between requests. Pressing Enter produces a one-cycle request pulse. The supervisor produces a one-cycle start_analysis pulse; Python then starts one worker process.")
p("The worker loads one local WAV, applies the inherited preprocessing and renders one spectrogram. It prepares the CNN input and runs its C root, then prepares the ResNet input and runs that C root. The C calls are sequential. A large-stack thread inside the worker accommodates the native temporary arrays. Only the worker imports the scientific libraries and loads the network libraries.")
p("After both calls, the worker returns the two raw scores. It does not decide which classification to accept. The parent presents the pair to the supervisor and keeps the payload unchanged through the terminal state. After displaying and logging the result, it reaps the worker, acknowledges the supervisor and clears the inputs for the next request.")
h("Deadline and execution limits")
p("A monotonic Python timer measures from request submission, including process startup and scientific imports. When the configured deadline expires, Python asserts timed_out; SCADE chooses ERROR. Python terminates and reaps the worker before another request can start. Using a process also allows a crashed C call to become a worker failure rather than a silent missing response.")
p("The 100 ms tick and 60 s initial deadline are teaching settings. Linux scheduling, startup and cleanup add delay; this is not a hard real-time guarantee. We will measure the two-model pipeline again rather than inherit the single-model timing conclusion from Laboratory 2.")

chapter("3 Requirements and decision policy")
p("Use the following identifiers in the model and in the test report. These requirements specify this laboratory prototype and its host protocol.")
table(["ID", "Required behavior"], [
    ("AI3-01", "On initialization or reset, the supervisor shall be IDLE, with no valid result and class_id = -1."),
    ("AI3-02", "A one-cycle request in IDLE shall lead to exactly one STARTING cycle and one start_analysis pulse. Requests while busy or terminal shall not launch another analysis."),
    ("AI3-03", "The comparator shall mark the score pair valid only if both float32 scores and the float32 threshold satisfy 0.0 <= value <= 1.0. NaN, infinity and out-of-range values shall be rejected."),
    ("AI3-04", "Each score >= threshold shall map to Murmur (1); every smaller valid score shall map to Normal (0). The host shall pass config.THRESHOLD to supervisor.threshold, connected to compare_models.threshold, and hold it unchanged until acknowledgment."),
    ("AI3-05", "While WAITING, a ready, valid and agreeing pair without a higher-priority fault shall lead to ACCEPTED and expose the common class with result_valid = true."),
    ("AI3-06", "While WAITING, a ready, valid and disagreeing pair shall lead to DISAGREEMENT, with result_valid = false and class_id = -1."),
    ("AI3-07", "A worker failure or a ready pair with an invalid score or threshold in WAITING shall lead to ERROR. Worker failure shall take priority over timeout and invalid data."),
    ("AI3-08", "When timed_out is asserted in WAITING, the supervisor shall reject a simultaneous otherwise acceptable pair. The host shall stop and reap the worker before another request."),
    ("AI3-09", "Reset shall have highest transition priority in every state. Terminal states shall persist until acknowledge or reset."),
    ("AI3-10", "The host shall allow one outstanding request, clear old inputs before a new request and hold the request threshold and current response until acknowledgment. No unavailable or previous result shall be displayed as a new accepted class."),
], [0.85, 5.92], 9.3)
p("Whenever result_valid is false, class_id must be -1. Never interpret -1 as Normal. DISAGREEMENT and ERROR are distinct outcomes even though both withhold a classification.")

chapter("4 Define the supervisor interface")
p("Create project AISupervisor under lab3/scade/AISupervisor. Add a Swan module named Supervision. In the module, create a node named supervisor and select a graphical body. Use the interface names below exactly; the supplied Python adapter writes these names before each cycle.")
h("Inputs to supervisor")
table(["Input", "Swan type", "Meaning and host behavior"], [
    ("request", "bool", "One-cycle pulse when Enter is pressed in IDLE. Clear on the next supervisor cycle."),
    ("reset", "bool", "One-cycle reset command. The console offers it between analyses. In simulation, test it from every state."),
    ("acknowledge", "bool", "One-cycle pulse after a terminal result has been displayed and its worker has been reaped."),
    ("pair_ready", "bool", "Both raw scores are available for this request. Initially false; hold true until acknowledgment once set."),
    ("worker_error", "bool", "WAV, preprocessing, loading, process or C-call failure. Hold true until acknowledgment."),
    ("timed_out", "bool", "The request deadline has expired. Hold true until acknowledgment."),
    ("cnn_score", "float32", "Raw score from cnn_70_10_20_KT_7_convs. Initially 0.0; meaningful only with pair_ready."),
    ("resnet_score", "float32", "Raw score from resnet50_murmur_detection. Initially 0.0; meaningful only with pair_ready."),
    ("threshold", "float32", "Shared value from config.THRESHOLD. Finite and in [0, 1]; held through acknowledgment."),
], [1.18, 0.78, 4.81], 9.2)
p("At startup, initialize every Boolean to false and both scores to 0.0. Set threshold from config.THRESHOLD before cycling the supervisor. Zero scores are placeholders until pair_ready is true. They are never accepted merely because they lie in the numeric range.")
h("Keep one response stable")
p("This minimal model relies on a held response: after setting pair_ready, do not change either score, the request threshold or a fault flag until acknowledge/reset. The terminal state's class and error outputs are computed from those held inputs. This avoids additional latches in the first graphical exercise. If you later connect an asynchronous producer that overwrites inputs, add snapshot registers and request identifiers before removing this assumption.")
p("No request identifier is needed in the supplied host because each request owns a separate worker and pipe, and that worker is gone before a new request starts. This assumption must be revisited if requests are queued or run in parallel.")

chapter("4 Define the supervisor outputs")
table(["Output", "Swan type", "Meaning"], [
    ("state_code", "int32", "A public numeric state code defined by our model, independent of generated internal enum values."),
    ("start_analysis", "bool", "True in STARTING only. Python launches the worker on this output."),
    ("busy", "bool", "True in STARTING and WAITING; false in all other states."),
    ("result_valid", "bool", "True in ACCEPTED only. This is the permission to use class_id."),
    ("class_id", "int32", "0 = Normal or 1 = Murmur in ACCEPTED; -1 in every other state."),
    ("disagreement", "bool", "True in DISAGREEMENT only. The result is inconclusive."),
    ("error_code", "int32", "0 = NONE; 1 = WORKER_FAILURE; 2 = TIMEOUT; 3 = INVALID_SCORE_OR_THRESHOLD. Nonzero in ERROR only."),
], [1.22, 0.78, 4.77], 9.5)
h("Internal values")
p("The supervisor needs three local flows from compare_models: scores_valid: bool, same_class: bool and cnn_class: int32. The comparison function also exposes resnet_class: int32 for simulation. You may connect it to a local variable of that name even if no state body consumes it.")
p("Use float32 for score and threshold inputs. Pass config.THRESHOLD to supervisor.threshold and wire it to compare_models.threshold. Only the numeric bounds are constant Expressions: 0.0_f32 and 1.0_f32; use -1_i32, 0_i32 through 5_i32 for integer outputs. Boolean literals are false and true.")
h("Create the graphical definitions")
steps([
    "Open the operator interface and add the nine inputs and seven outputs. Select node, because supervisor retains state between cycles.",
    "Add the local variables above to the node scope. Add Definition elements for their named values in the parent diagram.",
    "Create compare_models as a separate function in the same module. It has no memory; its complete construction follows in Section 5.",
    "Keep each output defined in exactly one place per active state. A Definition names a flow; an Expression supplies a value; a wire carries a value to the Definition.",
])

chapter("5 Build the graphical model comparator")
p("Inside Supervision, create a function named compare_models with a graphical body. Give it inputs cnn_score, resnet_score and threshold, all float32. Give it outputs scores_valid: bool, same_class: bool, cnn_class: int32 and resnet_class: int32. We are going to build all comparisons and decisions directly in this diagram.")
h("Create and place the blocks")
steps([
    "Place input Expression elements cnn_score, resnet_score and threshold. Fan threshold out to both classification comparisons and its own numeric-range checks.",
    "Place two float32 bound Expressions: 0.0_f32 and 1.0_f32. The threshold is an input Expression. Also place integer constants 0_i32 and 1_i32 for the class selectors.",
    "For the CNN, place a >= comparison, a <= comparison, and a Boolean and block. These produce cnn_in_range. Repeat the group for resnet_in_range.",
    "Check threshold against 0.0_f32 and 1.0_f32 and combine both comparisons into threshold_in_range. Combine all three range flags with AND blocks and connect the result to scores_valid.",
    "Place one >= comparison per model, with the score on the left and the threshold input on the right. Connect each Boolean to an if-then-else selector: true selects 1_i32, false selects 0_i32. Connect the selectors to cnn_class and resnet_class Definitions.",
    "Place an equality comparison between the two selector results. Connect its Boolean output to same_class. This compares classes rather than requiring identical scores.",
])
p("Name intermediate values cnn_in_range, resnet_in_range, cnn_positive and resnet_positive if this makes the drawing easier to inspect. Each optional local Definition must be driven once and declared with the appropriate bool type.")
h("Mathematical behavior")
code("""cnn_in_range = (cnn_score >= 0.0_f32) and (cnn_score <= 1.0_f32)
resnet_in_range = (resnet_score >= 0.0_f32) and (resnet_score <= 1.0_f32)
threshold_in_range = (threshold >= 0.0_f32) and (threshold <= 1.0_f32)
scores_valid = cnn_in_range and resnet_in_range and threshold_in_range
cnn_positive = cnn_score >= threshold
resnet_positive = resnet_score >= threshold
cnn_class = if cnn_positive then 1_i32 else 0_i32
resnet_class = if resnet_positive then 1_i32 else 0_i32
same_class = cnn_class = resnet_class""")
p("These lines describe the equations of the diagram; they are not a Python snippet. In Swan, '=' is equality. Python uses '==' for the same comparison. Preserve the float32 constant suffixes in the graphical Expressions.")

chapter("5 Wire every comparator connection")
p("The table names the blocks so you can reproduce the diagram without guessing which input receives which signal. Use the equivalent built-in comparison/Boolean/selector blocks available in your installed Catalog or Quick-Insert.")
table(["Destination block", "Inputs to connect", "Output connection"], [
    ("C1 CNN >= lower bound", "Left: cnn_score; right: 0.0_f32", "A1 input 1"),
    ("C2 CNN <= upper bound", "Left: cnn_score; right: 1.0_f32", "A1 input 2"),
    ("A1 Boolean and", "C1 and C2", "cnn_in_range; A3 input 1"),
    ("C3 ResNet >= lower bound", "Left: resnet_score; right: 0.0_f32", "A2 input 1"),
    ("C4 ResNet <= upper bound", "Left: resnet_score; right: 1.0_f32", "A2 input 2"),
    ("A2 Boolean and", "C3 and C4", "resnet_in_range; A3 input 2"),
    ("A3 Boolean and", "A1 and A2", "A5 input 1"),
    ("C8 / C9 threshold bounds", "threshold >= 0.0_f32; threshold <= 1.0_f32", "A4 Boolean and"),
    ("A4 Boolean and", "C8 and C9", "threshold_in_range; A5 input 2"),
    ("A5 Boolean and", "A3 and A4", "scores_valid Definition"),
    ("C5 CNN >= threshold", "Left: cnn_score; right: threshold", "S1 condition"),
    ("C6 ResNet >= threshold", "Left: resnet_score; right: threshold", "S2 condition"),
    ("S1 if then else", "Condition: C5; then: 1_i32; else: 0_i32", "cnn_class Definition; C7 left"),
    ("S2 if then else", "Condition: C6; then: 1_i32; else: 0_i32", "resnet_class Definition; C7 right"),
    ("C7 equality", "Left: S1; right: S2", "same_class Definition"),
], [1.63, 3.06, 2.08], 9.3)
h("Numeric validity must precede acceptance")
p("A NaN fails the inclusive range conjunction because its ordered comparisons are false. Positive infinity fails the upper bound; negative infinity fails the lower bound. Keep ordinary floating-point semantics when compiling; the supplied builder does not enable -ffast-math.")
p("The selectors may still produce an integer for invalid inputs. That value is only an intermediate calculation. A WAITING transition must require scores_valid before it can reach ACCEPTED or DISAGREEMENT. For example, NaN and 0.20 must produce ERROR, even if the intermediate classes happen to be equal.")
p("Build/check compare_models now. Set threshold = 0.5 for these examples. Simulate (0.20, 0.30), (0.80, 0.70), (0.20, 0.80), (threshold, threshold) and (-0.10, 0.30). Expected pairs of (scores_valid, same_class) are (true, true), (true, true), (true, false), (true, true) and (false, true). The final example demonstrates why class agreement alone is insufficient.")

chapter("6 Connect the comparator and create the automaton")
steps([
    "Open supervisor's parent graphical body. Place one instance block of Supervision::compare_models outside the automaton so it is evaluated every supervisor cycle.",
    "Connect input Expressions cnn_score, resnet_score and threshold to the matching compare_models instance ports. The supervisor threshold input receives config.THRESHOLD; no 0.5 constant is connected. Connect the four outputs to their local Definitions.",
    "Add one automaton from the Catalog or Quick-Insert. Create six states: IDLE, STARTING, WAITING, ACCEPTED, DISAGREEMENT and ERROR. Set IDLE as the only initial state in its properties.",
    "Arrange IDLE, STARTING and WAITING left to right, with the three terminal states to the right of WAITING. Add state bodies and transitions as described next.",
])
with tempfile.TemporaryDirectory() as folder:
    path = Path(folder) / "states.png"
    diagram(path, "states")
    doc.add_picture(str(path), width=Inches(6.7))
p("Figure 2. Overview of the graphical supervisor. Reset and acknowledgment connections are specified in the complete transition table.", "Caption")
p("The module contains a function for the score calculation and a node for the state machine. The neural networks themselves remain external C computations called by Python. Do not place the complete CNNs inside the supervisor's 100 ms logical cycle for this exercise.")
p("Create transitions by starting from a source state's connection arrow and finishing on the target state's edge. Enter the guard above the transition. Open its properties to set kind, priority and Restart mode explicitly. These operations are described in Ansys's Creating Automatons guide [1]. Menu layout and icons can vary by installed release.")

chapter("7 Define the body of every state")
p("In each state's inner diagram, place seven output Definitions using the supervisor output names. For a constant output, place its typed constant Expression and connect it to the matching Definition. The automaton selects one set of definitions per cycle. Do not add a second driver for those outputs in the parent diagram.")
table(["State", "state_code", "start_analysis", "busy", "result_valid", "disagreement"], [
    ("IDLE", "0_i32", "false", "false", "false", "false"),
    ("STARTING", "1_i32", "true", "true", "false", "false"),
    ("WAITING", "2_i32", "false", "true", "false", "false"),
    ("ACCEPTED", "3_i32", "false", "false", "true", "false"),
    ("DISAGREEMENT", "4_i32", "false", "false", "false", "true"),
    ("ERROR", "5_i32", "false", "false", "false", "false"),
], [1.23, 0.9, 1.15, 0.8, 1.15, 1.54], 8.6)
table(["State", "class_id connection", "error_code connection"], [
    ("IDLE", "-1_i32", "0_i32"),
    ("STARTING", "-1_i32", "0_i32"),
    ("WAITING", "-1_i32", "0_i32"),
    ("ACCEPTED", "cnn_class local flow", "0_i32"),
    ("DISAGREEMENT", "-1_i32", "0_i32"),
    ("ERROR", "-1_i32", "Error selector described below"),
], [1.4, 2.35, 3.02], 9.3)
h("ACCEPTED and ERROR need two additional connections")
p("In ACCEPTED, place an Expression reading cnn_class and wire it to class_id. It is also the ResNet class because the entry guard requires same_class. Keep the two input scores and threshold unchanged until acknowledgment so this class remains stable.")
p("In ERROR, build two nested if-then-else selectors. The inner selector uses timed_out as its condition, 2_i32 as its true input and 3_i32 as its false input. The outer selector uses worker_error as its condition, 1_i32 as its true input and the inner selector output as its false input. Connect the outer output to error_code.")
code("if worker_error then 1_i32 else (if timed_out then 2_i32 else 3_i32)")
p("Both fault flags are held by Python until acknowledgment. An invalid score or threshold is the remaining entry reason when neither flag is true. Transition priority and error selection use the same order: reset, worker failure, timeout, invalid data, then disagreement/agreement.")

chapter("8 Draw all transitions and set their priorities")
p("Use Restart mode for every target. No transition actions or final states are needed. For a source with several strong transitions, a smaller priority number has precedence [2]. The same priority number may be used for a weak transition because strong transitions are evaluated first.")
table(["Source", "Target", "Kind and priority", "Guard"], [
    ("IDLE", "IDLE", "Strong 1", "reset"),
    ("IDLE", "STARTING", "Weak 1", "request"),
    ("STARTING", "IDLE", "Strong 1", "reset"),
    ("STARTING", "WAITING", "Weak 1", "true"),
    ("WAITING", "IDLE", "Strong 1", "reset"),
    ("WAITING", "ERROR", "Strong 2", "worker_error"),
    ("WAITING", "ERROR", "Strong 3", "timed_out"),
    ("WAITING", "ERROR", "Strong 4", "pair_ready and not scores_valid"),
    ("WAITING", "DISAGREEMENT", "Strong 5", "pair_ready and scores_valid and not same_class"),
    ("WAITING", "ACCEPTED", "Strong 6", "pair_ready and scores_valid and same_class"),
    ("ACCEPTED", "IDLE", "Strong 1", "reset"),
    ("ACCEPTED", "IDLE", "Strong 2", "acknowledge"),
    ("DISAGREEMENT", "IDLE", "Strong 1", "reset"),
    ("DISAGREEMENT", "IDLE", "Strong 2", "acknowledge"),
    ("ERROR", "IDLE", "Strong 1", "reset"),
    ("ERROR", "IDLE", "Strong 2", "acknowledge"),
], [1.18, 1.15, 1.12, 3.32], 8.9)
p("With no true outgoing guard, remain in the current state. Do not draw request transitions from WAITING or terminal states. Acknowledge is intentionally ignored while busy. The console does not offer cancellation during an analysis; reset while busy is tested at the model level only.")
p("The editable file scade/transitions.csv repeats this table. Compare every row with the GUI properties after drawing the arrows. Keep it synchronized if you change the intended behavior.")

chapter("8 Understand the cycle timing")
p("A weak transition evaluates the source body now and selects the target for the next cycle. A strong transition selects and evaluates the target body in the current cycle. At most one transition fires per cycle [3]. These distinctions determine exactly when Python observes start_analysis and result_valid.")
p("IDLE to STARTING is weak, and STARTING to WAITING is weak. Therefore STARTING is evaluated once and produces one launch pulse. Making IDLE to STARTING strong would change this timing: its strong entry suppresses the outgoing weak transition in that cycle and can make STARTING last an extra cycle. Keep the kinds in the table.")
h("Normal request with an agreeing response")
table(["Tick", "Inputs changed before cycle", "State output", "Important outputs"], [
    ("0", "All defaults; threshold=0.5 held through tick 6", "IDLE", "start=false; valid=false; class=-1"),
    ("1", "request=true", "IDLE", "Weak transition selects STARTING"),
    ("2", "request=false", "STARTING", "start=true; launch worker once"),
    ("3", "No response yet", "WAITING", "busy=true; valid=false"),
    ("4", "pair_ready=true; scores=0.20, 0.30", "ACCEPTED", "valid=true; class=0 this cycle"),
    ("5", "Hold response unchanged", "ACCEPTED", "valid=true; class=0"),
    ("6", "acknowledge=true; hold response", "IDLE", "valid=false; class=-1"),
    ("7", "Clear all inputs", "IDLE", "Ready; set threshold from config before the next request"),
], [0.44, 2.65, 1.13, 2.55], 9.2)
p("If the worker already returned before tick 3, its strong decision can make ACCEPTED or DISAGREEMENT the active state at tick 3. The trace may then show IDLE, STARTING, ACCEPTED with no displayed WAITING cycle. The selected WAITING state was still the source of the decision.")
h("Simultaneous signals")
p("With threshold = 0.5 held in WAITING, set pair_ready=true with scores 0.80 and 0.70 and timed_out=true. Expect ERROR and error_code=2 immediately. Add worker_error=true and expect error_code=1. Add reset=true and expect IDLE, error_code=0 and class_id=-1. This exercise checks the ordering of overlapping guards.")

chapter("9 Simulate the graphical model before exporting")
p("Build/check the project and resolve all typing, multiple-definition and initialization errors. Create a simulation job or harness for Supervision::supervisor using the workflow available in your installed release. Observe every input, the comparator locals and all seven public outputs. For the original score examples in this section and Section 8, explicitly set threshold = 0.5 and keep it stable through acknowledgment.")
steps([
    "Reset the operator and apply the tick sequence from Section 8. Keep request high for one cycle only. Confirm that start_analysis is high once.",
    "Repeat the request with scores 0.80 and 0.70. Confirm ACCEPTED, class_id=1 and result_valid=true.",
    "Repeat with 0.20 and 0.80, then reverse the models. Both requests must reach DISAGREEMENT, with no usable class.",
    "With threshold = 0.5, test exactly 0.50 and 0.50, then 0.499 and 0.50. The first pair is accepted as Murmur; the second disagrees.",
    "Supply a ready pair containing -0.10 or 1.10. Confirm ERROR, error_code=3. If the GUI cannot enter NaN/infinity, use the native Python check after exporting to exercise those values.",
    "Set worker_error without pair_ready, then repeat with timed_out. Confirm error codes 1 and 2. Test the simultaneous-signal priorities from Section 8.",
    "Pulse request and acknowledge while WAITING. Neither may start a second analysis or end the request. Hold a terminal response for several cycles; acknowledge must return to IDLE.",
    "Apply reset from each state. Then make a new request with pair_ready=false, even if the old numeric scores remain visible. Confirm no class is valid until a new ready response arrives.",
])
h("Add traceability links")
p("Use the model's Requirements/Traceability panel to link AI3-03 and AI3-04 to the range and threshold blocks, AI3-02 to the request/start transitions, AI3-05/06 to the agreement/disagreement transitions, AI3-07/08 to the fault transitions, and AI3-01/09 to reset and terminal behavior. Link AI3-10 to the host protocol description and its checks as well as the model gating.")
p("Save screenshots of the comparator, the automaton and one successful and one rejected request. The Python CSV checks introduced later record expected behavior against requirement IDs; they do not automatically prove that you created the GUI traceability links.")

chapter("10 Generate the supervisor C and Python wrapper")
p("Perform this section on the Windows computer with SCADE One installed. The Pi will only compile and run the already generated sources.")
steps([
    "Create a Code Generation job named CodeGenerationJob_supervisor and select Supervision::supervisor as its sole root. Keep the default interface with separate inputs and outputs, which the Python wrapper supports [4].",
    "Run the job successfully. Record its actual jobs/codegen_... directory name. It is not necessarily the same as the IDE job name.",
    "From lab3/scade, run generate_wrapper.py using your installed Scade One path and job name. Use the PyScadeOne environment compatible with that installed release.",
])
code('''py -3 generate_wrapper.py --install "C:\\Program Files\\Ansys Inc\\v261\\Scade One Student\\Scade One" --job CodeGenerationJob_supervisor''')
p("The supplied script loads AISupervisor/AISupervisor.sproj, loads its jobs and invokes PythonWrapper with output='supervisor_wrapper'. It follows the existing repository API. Inspect the exported proxy: its root class should be supervisor_Supervision and its public inputs/outputs should match Section 4. If your release changes naming, update the corresponding config.py fields rather than editing generated originals. After adding threshold to the public supervisor interface, regenerate the supervisor C and Python wrapper and rebuild its target library. The two NN exports do not need regeneration.")
h("Transfer the complete sources")
code("""lab3/scade/
  AISupervisor/AISupervisor.sproj
  AISupervisor/assets/Supervision.swan
  AISupervisor/jobs/<actual codegen ID>/out/code/*.c
  AISupervisor/jobs/<actual codegen ID>/out/code/*.h
  supervisor_wrapper/supervisor_wrapper.py
  supervisor_wrapper/supervisor_wrapper.c
  supervisor_wrapper/swan_config.h
  supervisor_wrapper/<other generated export files>""")
p("Transfer the entire generated code and wrapper directories rather than only the root C file. Retain the original headers, manifests and Windows files unchanged. Use your own branch, USB storage or a separate archive. Local student exports are ignored by lab3/scade/.gitignore; for Git transfer, deliberately add the required export directories on your own branch and verify the included files before committing.")
p("A stateful supervisor needs its generated allocation, initialization and reset support. Unlike the two stateless NN roots, it cannot be integrated by simply discarding the wrapper allocation helper. Our native build includes supervisor_wrapper.c and preserves its context pointer API.")

chapter("11 Prepare the Raspberry Pi application")
p("Use the same Raspberry Pi 3 Model B and 64-bit OS as in Laboratory 2. Open the repository on the Pi and change to src/SCADE_AI_labs/lab3/raspberry_pi. All commands below run from that directory unless stated otherwise.")
code("""uname -m
getconf LONG_BIT
sudo apt update
sudo apt install --no-install-recommends build-essential file time \\
  python3-venv python3-pip libsndfile1 python3-numpy \\
  python3-scipy python3-matplotlib
python3 -m venv --system-site-packages .venv
.venv/bin/python -m pip install --only-binary=:all: "librosa>=0.10"
. .venv/bin/activate""")
p("Expect aarch64 and 64. If a working environment already contains the required scientific packages, you may activate it instead. This laboratory does not need TensorFlow, Keras or the Scade One API on the Pi. Binary-only installation avoids accidentally compiling large scientific dependencies on the 1 GB board; if no wheel matches, record the package, Python version and OS architecture before changing the environment.")
h("Set the paths")
p("Copy an unfiltered local dataset WAV to raspberry_pi/recordings/recording.wav. Alternatively, supply --wav /absolute/path/to/recording.wav at runtime. Do not copy the Lab 2 Pi implementation or its generated local output directories.")
p("In config.py, set SUPERVISOR_JOB to the actual codegen directory from the Windows project. Confirm SUPERVISOR_PROJECT, SUPERVISOR_EXPORT, SUPERVISOR_MODULE and SUPERVISOR_CLASS. Keep the same module and operator names from the modeling instructions to avoid unnecessary configuration changes. Set THRESHOLD in this same file, using validation data to choose its value. run.py snapshots and validates it at each request, converts it to float32 and supplies supervisor.threshold on every cycle; the model wires this input directly to compare_models.threshold. Restart the application after editing config.py.")
code("""SUPERVISOR_JOB = "codegen_<your actual ID>"
SUPERVISOR_MODULE = "supervisor_wrapper"
SUPERVISOR_CLASS = "supervisor_Supervision"
TICK_SECONDS = 0.1
TIMEOUT_SECONDS = 60.0
THRESHOLD = 0.5  # Editable shared threshold passed into SCADE""")
p("The two NN job IDs are already configured from the supplied Lab 2 generated projects. Their roots are stateless and their array layouts were inspected from the original C headers and generated proxies. The original source wrapper folders use the spelling Wrappper_<model> with three letters p; this is retained in the builder's read-only paths.")

chapter("12 Compile and check the native components")
code("""python3 build_native.py --target models --check
python3 build_native.py --target models
python3 check_models.py
python3 build_native.py --target supervisor --check
python3 build_native.py --target supervisor
python3 check_supervisor.py""")
p("The --check commands inspect available inputs without compiling or writing. The models target reads the original generated NN jobs and their constants/math resources directly. The supervisor target reads your new generated job and allocation helper. Every library is compiled sequentially with C99, -O2 and position-independent code; Linux links shared libraries with unresolved-symbol checking and libm.")
p("For the supervisor's Windows allocation helper, the compiler disables the __declspec export annotation for this target build. The builder does not rewrite the generated C. It creates a target-local Python proxy copy with its DLL path changed to the new shared library and the cycle/reset return declarations corrected to void. Its allocation function still returns a pointer. If the expected proxy pattern differs, the builder stops and asks you to inspect the actual export.")
table(["Component", "Target-local output under raspberry_pi/generated"], [
    ("CNN", "cnn_70_10_20_KT_7_convs/libmodel.so"),
    ("Truncated ResNet50", "resnet50_murmur_detection/libmodel.so"),
    ("Supervisor", "supervisor/libsupervisor.so and supervisor_wrapper.py"),
], [1.5, 5.27], 9.3)
code("find generated -name '*.so' -exec file {} \\;")
p("On the Pi, expect Linux ELF ARM aarch64 libraries. A Windows DLL or macOS dylib cannot run there. Local macOS builds use .dylib only for development checks; rebuild on the Pi.")
p("check_models.py transfers zero tensors through the real C roots and checks that the returned scores are finite and in range. This confirms the native call path only. check_supervisor.py runs controlled cycle sequences against your generated supervisor and writes results/supervisor_native.csv. A failed assertion identifies the test, tick, field, expected value and actual outputs.")
p("For preparation without a SCADE export, python3 check_supervisor.py --reference tests the executable Python specification and writes a separately named reference CSV. The ordinary application and default check never silently substitute this specification for the generated SCADE model.")

chapter("13 Review the Python source and model boundary")
table(["File", "What to inspect"], [
    ("config.py", "Two model profiles, paths, public supervisor field names, shared THRESHOLD, tick and deadline settings."),
    ("audio.py", "Independent implementation of the inherited WAV, filter, STFT, plot and tensor transformations."),
    ("native_models.py", "Handwritten ctypes C wrapper, typed tensor pointers and sequential C calls on a 64 MiB native thread stack."),
    ("supervisor.py", "Load the generated proxy, create one context, reset once, set every input, including threshold and call exactly one cycle per tick."),
    ("run.py", "Console requests, isolated worker, held response, monotonic deadline, native decisions and CSV trace."),
    ("build_native.py", "Compile original generated sources to new Lab 3 outputs. No dependency on the earlier Pi application."),
    ("check_supervisor.py", "The same requirement checks can target the generated supervisor or the explicitly selected Python specification."),
    ("check_pipeline.py", "Synthetic audio and host process checks using the reference specification; not evidence of SCADE execution."),
], [1.45, 5.32], 9.4)
h("A small wrapper is enough for the stateless networks")
p("The NN C roots each take a pointer to a fixed-size float32 tensor and a pointer to one float32 output array. native_models.py declares these argument types and restype=None, copies a contiguous tensor, calls the root and reads output[0]. The actual root symbol is <model_name>_<model_name>. There is no model context or reset operation for these two exported networks.")
p("The supervisor is different: its proxy creates native state and retains it across cycles. Instantiate Supervisor once, reset at startup, and reuse it for all ticks and requests. Recreating it each tick would repeatedly return to IDLE and prevent the state machine from progressing.")
p("Python performs no threshold arbitration in the application. It transfers the configured threshold and both raw scores, prints them as diagnostics and uses result_valid, class_id, disagreement and error_code returned by SCADE. The independent Python specification exists solely to exercise the protocol and expected behavior before the graphical export is available. Threshold selection remains a configuration decision; threshold comparisons and agreement remain in SCADE.")

chapter("13 Preserve preprocessing and keep the request loop small")
p("The input contract remains the one learned by the Laboratory 2 models. Changing it changes the meaning of the inference experiment even when the network weights stay the same.")
table(["Stage", "Retained behavior"], [
    ("WAV", "librosa mono float32 loading at the original rate, with no segmentation, truncation or resampling."),
    ("Filter", "Order-11 Butterworth low-pass at 600 Hz, direct coefficients and lfilter. Sample rate must exceed 1200 Hz."),
    ("STFT and plot", "8192 FFT/window, hop 512, amplitude-to-dB relative to max; 6 x 4 inch plot at 100 dpi, axes/title/colorbar and 0–1000 Hz range retained."),
    ("Shared image", "Integer grayscale conversion of the RGB plot, then half-pixel bilinear resize to 64 x 64. One rendered plot is shared by the two model preparations."),
    ("CNN", "64 x 64 x 1 float32 grayscale divided by 255."),
    ("ResNet", "64 x 64 x 3 float32 replicated grayscale restored to the 0–255 scale, then subtract BGR means [103.939, 116.779, 123.68]."),
], [1.08, 5.69], 9.1)
p("The inherited spectrogram plotting call retains its original time-axis convention. Do not silently change its rendering parameters in this integration exercise: plots are model inputs. The direct-form filter can become numerically unstable at high sample rates, and the complete WAV/STFT/plot consume memory proportional to recording length. A separate preprocessing revision would need renewed tensor and prediction comparison.")
h("Host loop in pseudocode")
code("""snapshot config.THRESHOLD as float32; clear response and pulse request
repeat:
    observe worker response or worker failure
    assert timed_out when the request deadline expires
    cycle the native supervisor with the current inputs and held threshold
    if start_analysis: launch one worker
    if terminal state: stop polling
    wait approximately one tick interval
stop and reap the worker
display the native supervisor result and save the trace
pulse acknowledge, then clear inputs before a new request""")
p("The worker boundary keeps a long native inference call from blocking supervisor ticks. The process is created once per request and performs both inferences; the program does not build a queue, a web server or a continuous microphone stream.")

chapter("14 Run controlled integration scenarios")
p("Start with simulated scores while still using the real generated SCADE supervisor. These scenarios let you choose an outcome without searching the dataset for a particular model disagreement. The table uses config.THRESHOLD = 0.5 for the fixed-score scenarios. Changing the threshold can change their classifications. The boundary scenario always injects the current request threshold into both scores.")
code("""python3 run.py --once --scenario normal
python3 run.py --once --scenario murmur
python3 run.py --once --scenario boundary
python3 run.py --once --scenario disagree
python3 run.py --once --scenario invalid
python3 run.py --once --scenario error
python3 run.py --once --scenario timeout --timeout 2""")
table(["Scenario", "Injected behavior", "Expected terminal output"], [
    ("normal", "0.20, 0.30", "ACCEPTED; valid=true; class=0"),
    ("murmur", "0.80, 0.70", "ACCEPTED; valid=true; class=1"),
    ("boundary", "threshold, threshold", "ACCEPTED; class=1"),
    ("disagree", "0.20, 0.80", "DISAGREEMENT; class=-1"),
    ("invalid", "NaN, 0.70", "ERROR; code=3; class=-1"),
    ("error", "Worker raises an exception", "ERROR; code=1; class=-1"),
    ("timeout", "Worker waits beyond deadline", "ERROR; code=2; worker reaped"),
], [0.9, 2.6, 3.27], 9.4)
h("Then analyse the local WAV")
code("python3 run.py --wav /absolute/path/to/recording.wav")
p("Press Enter once and wait for the outcome. Press Enter again to repeat the analysis of the same file. The next prompt appears only after cleanup and acknowledgment. Use r to reset between analyses and q to leave the application. For a new recording, restart with another --wav path or change RECORDING_PATH in config.py.")
p("The program prints the float32 request threshold, raw scores, state changes, the accepted class or reason for withholding it, request duration and both C-call times when available. It writes one results/trace_<timestamp>.csv per request, including every public input (including threshold) and output at each tick. The last row is the terminal decision before acknowledgment.")
p("With --once, the process exits after one request, which makes fresh-process measurements convenient. It does not declare that an accepted score matches the recording's ground truth.")

chapter("15 Verify requirements using cycle tests")
p("Run check_supervisor.py after every change to the graphical model and regenerate/recompile first. Each test resets the operator by constructing a new instance, sends documented inputs and asserts the public outputs. TC-10 contains six invalid-number variants. TC-01 through TC-16 explicitly supply threshold = 0.5 regardless of config.py. TC-17 through TC-23 exercise nondefault thresholds, exact boundaries, terminal hold and invalid threshold values.")
table(["Test", "Case", "Requirement IDs"], [
    ("TC-01", "Startup, weak request timing, one launch pulse and WAITING", "AI3-01, AI3-02"),
    ("TC-02", "Agreeing Normal, terminal hold and acknowledgment", "AI3-03, 04, 05"),
    ("TC-03", "Agreeing Murmur, terminal hold and acknowledgment", "AI3-03, 04, 05"),
    ("TC-04", "Both scores exactly 0.5; explicit threshold=0.5", "AI3-03, 04, 05"),
    ("TC-05/06", "Both scores 0.0 / both 1.0", "AI3-03, 04, 05"),
    ("TC-07/08", "Disagreement in either model order", "AI3-06"),
    ("TC-09", "0.499 versus 0.5; explicit threshold=0.5", "AI3-06"),
    ("TC-10", "NaN in either model, positive/negative infinity, values outside [0,1]", "AI3-03, AI3-07"),
    ("TC-11", "Worker failure without a ready pair", "AI3-07"),
    ("TC-12", "Timeout simultaneous with an agreeing ready pair", "AI3-08"),
    ("TC-13", "Worker failure has priority over timeout", "AI3-07, AI3-08"),
    ("TC-14", "Reset has priority over request, readiness and fault", "AI3-09"),
    ("TC-15", "Busy ignores request/acknowledge; a new request has no valid old result", "AI3-02, AI3-10"),
    ("TC-16", "An unsolicited pair in IDLE is ignored", "AI3-10"),
    ("TC-17/18", "Nondefault thresholds 0.75 and 0.25 change the accepted class", "AI3-04, AI3-05"),
    ("TC-19/20", "Exact equality and disagreement at threshold 0.625", "AI3-04, AI3-06"),
    ("TC-21/22", "Threshold endpoints 0.0 and 1.0", "AI3-03, AI3-04"),
    ("TC-23", "Invalid threshold rejects a ready score pair", "AI3-03, AI3-07"),
], [0.8, 4.55, 1.42], 8.9)
p("The CSV provides test-to-requirement evidence for the selected backend. A reference CSV validates only the Python specification, not your diagram. A native CSV validates the observed generated-C behavior for these cases; review GUI links and host-process cleanup separately.")
p("For host checks, run python3 check_pipeline.py. It creates a synthetic WAV, checks the tensor formats, exercises all process outcomes with the explicitly selected reference supervisor and verifies missing-file error propagation, configuration validation and threshold propagation/hold through acknowledgment. Also inspect the controlled native scenarios in Section 14 to check the full SCADE/host connection.")

chapter("16 Measure execution on the one GB board")
code("/usr/bin/time -v python3 run.py --once --wav /absolute/path/to/recording.wav")
p("Record the complete wall time, the application's request time, each C-call time and the memory report. Keep the first run, which may initialize plotting and scientific-library caches, then repeat fresh-process runs. Do not include compilation in inference time.")
p("The initial 60 s deadline now covers a request with two model calls, worker startup and preprocessing. It is configurable and it does not demonstrate that the complete process finishes in 60 s. External wall time also includes parent startup, logging, acknowledgment and shutdown. A timeout ends the request as an error; it is not a valid classification.")
h("Memory measurements need the worker")
p("The parent remains relatively small, while the worker holds scientific libraries, WAV data, STFT/plot arrays, the model libraries and native stack. Sequential model calls avoid concurrent inference threads, but both libraries may remain mapped in the same worker. The 64 MiB stack setting is an allocation choice, not a measured total memory bound.")
p("On Linux, /usr/bin/time -v reports maximum resident set size in KiB. Keep this reported process statistic, but do not assume it equals the peak simultaneous sum of parent and child RSS. Observe parent and worker together during execution if you need that combined value, and record system available memory and swap activity. The OS and desktop also consume part of the 1 GB RAM.")
table(["Measurement", "Run 1", "Run 2", "Run 3"], [
    ("Recording duration and sample rate", "", "", ""),
    ("Request threshold, outcome and raw scores", "", "", ""),
    ("CNN C-call time", "", "", ""),
    ("ResNet C-call time", "", "", ""),
    ("Request time through worker cleanup", "", "", ""),
    ("Complete wall time", "", "", ""),
    ("Reported maximum RSS and measurement method", "", "", ""),
    ("System memory/swap observation", "", "", ""),
], [3.15, 1.2, 1.2, 1.22], 9.4)
p("Proposed exercise: compare these measurements with your Laboratory 2 single-model runs. Explain which work is shared, which is repeated and whether the two-model integration fits the available time and memory. Keep the original result if a run times out; do not report the last successful score as its outcome.")

chapter("17 External calls as a further integration exercise")
p("The implemented application has three native components coordinated by Python: two stateless network roots and one stateful SCADE supervisor. This is sufficient to practice wrappers and a typed communication boundary. Another architecture can call external C through an imported SCADE operator.")
steps([
    "Define the proposed operator's input/output types and whether it is stateless. Its C implementation must match the generated interface exactly; inspect headers rather than assuming a function signature.",
    "Write a small maintained C bridge around the selected NN root. Keep the model tensor layout, float32 input contract and raw-score semantics unchanged.",
    "Connect the imported operator in a separate integration node and provide its external source and model resources to the code-generation/build configuration supported by your installed release.",
    "Measure its execution time and decide how a long call affects the surrounding synchronous cycle. Keep request management and result validation explicit. An imported call does not create asynchronous execution by itself.",
])
p("This extension is a design exercise; the supplied Pi code implements the Python-orchestrated route. Do not add a synchronous imported CNN call to the existing supervisor and continue claiming 100 ms supervisor service without measuring it.")
h("Proposed practical exercises")
bullets([
    "Build the exact diagrams, then redraw compare_models with more compact Expressions. Compare readability and the resulting truth table without changing behavior.",
    "Use the same local WAV for both models and explain why it still needs two different tensor formats. Save both raw scores for several recordings; identify an actual disagreement if one occurs.",
    "Propose a low-confidence outcome, such as rejecting scores close to the configured threshold. Define its requirement, transitions and boundary tests before changing the model. Select any threshold on validation data rather than tuning it on the final test set.",
    "Extend the protocol with a request identifier and explicit response latches only if you allow queued requests or independent producers. Explain which assumptions this replaces.",
])

chapter("18 Deliverables and final questions")
p("Submit the saved Scade One project with its graphical comparator and supervisor, screenshots and simulation traces, the generated supervisor export and target build instructions, the new Pi source, supervisor_native.csv, at least one request trace per controlled scenario and the real-WAV timing/memory worksheet. State which platform and backend produced each result.")
p("Keep generated originals separate from maintained source. Do not submit a reference-only result as proof that the graphical model ran. Numerical equivalence of the inherited network exports, predictive accuracy and target performance are separate checks from supervisor behavior.")
h("Final questions")
for question in [
    "1. Why are pair_ready and result_valid different signals? Give an example in which the first is true and the second is false.",
    "2. What happens when cnn_score is NaN and resnet_score is 0.20? Which blocks and transition prevent acceptance?",
    "3. Why do the two weak transitions produce one start_analysis pulse? What changes if IDLE to STARTING is made strong?",
    "4. With threshold = 0.5, why does 0.50 versus 0.50 mean Murmur, whereas 0.499 versus 0.50 produces disagreement? What changes for scores 0.60 and 0.70 at threshold = 0.75?",
    "5. Which outcome wins when an acceptable response and timed_out appear together? What if worker_error is also true?",
    "6. Why is the supervisor instantiated once, while each request uses a fresh inference process?",
    "7. Why is the generated allocation helper needed for the supervisor but unnecessary for the two inspected stateless NN roots?",
    "8. What would have to change if the response inputs could be overwritten before acknowledgment?",
    "9. Can two agreeing classifiers establish that a recording is clinically normal? Explain the limits of this comparison.",
    "10. Which measurements and artifacts demonstrate correct integration, and which additional evidence is needed for accuracy and execution on the Raspberry Pi?",
]:
    p(question)
h("Reference documentation")
for source in [
    "[1] Ansys Scade One 2024 R2, Creating Automatons. GUI operations and transition properties. https://ansyshelp.ansys.com/public/Views/Secured/ScadeOne/v242/en/ScadeOne/techdoc/concepts_explanations/tools/creating_state_machines.html",
    "[2] Ansys Scade One 2025 R2, Transition. Kind, priority and target mode. https://ansyshelp.ansys.com/public/Views/Secured/ScadeOne/v252/en/ScadeOne/techdoc_en-US/references/language/lr_transition_block.html",
    "[3] Ansys Scade One 2025 R2, automaton. Logical cycle semantics. https://ansyshelp.ansys.com/public/Views/Secured/ScadeOne/v252/en/ScadeOne/techdoc_en-US/references/language/lr_automaton.html",
    "[4] PyScadeOne, Python wrapper service and supported interfaces. Consult the page matching your installed release. https://scadeone.docs.pyansys.com/version/dev/api/svc/pywrapper.html",
]:
    para = p(source)
    for run in para.runs:
        run.font.size = Pt(8)
p("The GUI references above document their stated releases. Use the installed Scade One documentation for release-specific menus and generator configuration. The supplied export script follows the repository's existing PyScadeOne API usage.")

for border in list(doc.element.iter(qn("w:pBdr"))):
    border.getparent().remove(border)
doc.save(OUTPUT)
print(OUTPUT)
