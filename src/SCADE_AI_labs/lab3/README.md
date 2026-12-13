# Laboratory 3 — Integrating AI Models into SCADE-Based Systems

Start with `Lab3_Integrating_AI_Models_into_SCADE_Based_Systems.docx`.
It continues AI Lab 2, using the same two exported float32 networks and
the same audio/image preprocessing contract. All lesson material is English.

- `scade/`: GUI construction and export instructions, transition table,
  and Windows wrapper-generation script. Build the graphical model yourself.
- `raspberry_pi/`: independent Lab 3 application, checks and native builder.
- `tools/build_handout.py`: reproducible initial Word authoring source.

The existing `src/SCADE_AI_labs/raspberry_pi/` application is neither
imported nor executed. The new builder reads the original Lab 2 generated
C projects and vendor headers directly, writes only Lab 3 local outputs,
and uses its own handwritten NN ctypes adapter. No WAV is copied from Lab 2.

The Word document is the editable handout. After editing it manually, do
not rerun the initial builder unless you have also incorporated those edits
into its source. No Lab 3 web page or Markdown handout is published yet.

See `raspberry_pi/README.md` for commands and the maintainer record at
`project_docs/labs/scade-ai-lab-3-integration.md` for validation boundaries.
