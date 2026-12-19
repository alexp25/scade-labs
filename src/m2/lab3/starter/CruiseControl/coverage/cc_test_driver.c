/*
 * cc_test_driver.c -- Module 2 Lab 3 (structural coverage of generated code)
 *
 * A minimal C test driver for the code that Scade One generates from the
 * Lab 4 Cruise Control model (CC_design::cruise_control). It replays ONE
 * scenario CSV (same format as CruiseControl/scenarios/*.csv) against the
 * generated cruise_control_CC_design() step function and prints one line
 * per cycle on stdout:
 *
 *     cycle,throttle
 *     1,0
 *     2,0.150000006
 *     ...
 *
 * The driver is hand-written test code. It is compiled WITHOUT coverage
 * instrumentation; only the generated files are instrumented, so the
 * coverage report measures the generated code and nothing else.
 *
 * Inputs read from the CSV header (by name, order does not matter):
 *   on, v_speed, brake, accel, res, set_point   -- the node's inputs
 *   reset (optional)                            -- if True on a row, the
 *        driver calls cruise_control_reset_CC_design() BEFORE that cycle
 *        (the same thing the Python wrapper's cc.reset() does)
 * All other columns (cycle, set, expected_throttle, req, note, ...) are
 * ignored here; the Python script (run_coverage.py) checks the expected
 * values against this driver's output.
 *
 * Usage:  cc_test_driver <scenario.csv>
 * Exit codes: 0 ok, 1 usage / file error, 2 malformed CSV.
 */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "cruise_control_CC_design.h"

#define MAX_LINE 4096
#define MAX_COLS 64

/* Split one CSV line in place (handles "quoted, fields"). Returns column count. */
static int split_csv(char *line, char *cols[], int max_cols)
{
    int n = 0;
    char *p = line;

    while (n < max_cols) {
        char *out;
        cols[n++] = p;
        out = p;
        if (*p == '"') {
            p++;
            while (*p) {
                if (p[0] == '"' && p[1] == '"') { *out++ = '"'; p += 2; }
                else if (*p == '"') { p++; break; }
                else { *out++ = *p++; }
            }
        }
        while (*p && *p != ',' && *p != '\r' && *p != '\n') {
            *out++ = *p++;
        }
        if (*p == ',') {
            *out = '\0';
            p++;
            continue;
        }
        *out = '\0';
        break;
    }
    return n;
}

static int find_col(char *header[], int n, const char *name)
{
    int i;
    for (i = 0; i < n; i++) {
        if (strcmp(header[i], name) == 0) {
            return i;
        }
    }
    return -1;
}

static swan_bool parse_bool(const char *s)
{
    return (swan_bool)(strcmp(s, "True") == 0 || strcmp(s, "true") == 0 ||
                       strcmp(s, "1") == 0);
}

int main(int argc, char *argv[])
{
    static char header_line[MAX_LINE];
    static char line[MAX_LINE];
    char *header[MAX_COLS];
    char *cols[MAX_COLS];
    int n_header;
    int c_cycle, c_on, c_v, c_brake, c_accel, c_res, c_sp, c_reset;
    FILE *f;
    outC_cruise_control_CC_design ctx;
    int row = 0;

    if (argc != 2) {
        fprintf(stderr, "usage: %s <scenario.csv>\n", argv[0]);
        return 1;
    }
    f = fopen(argv[1], "r");
    if (f == NULL) {
        fprintf(stderr, "cannot open %s\n", argv[1]);
        return 1;
    }
    if (fgets(header_line, sizeof header_line, f) == NULL) {
        fprintf(stderr, "%s: empty file\n", argv[1]);
        fclose(f);
        return 2;
    }
    n_header = split_csv(header_line, header, MAX_COLS);
    c_cycle = find_col(header, n_header, "cycle");
    c_on    = find_col(header, n_header, "on");
    c_v     = find_col(header, n_header, "v_speed");
    c_brake = find_col(header, n_header, "brake");
    c_accel = find_col(header, n_header, "accel");
    c_res   = find_col(header, n_header, "res");
    c_sp    = find_col(header, n_header, "set_point");
    c_reset = find_col(header, n_header, "reset");   /* optional */
    if (c_on < 0 || c_v < 0 || c_brake < 0 || c_accel < 0 || c_res < 0 || c_sp < 0) {
        fprintf(stderr, "%s: header must contain on,v_speed,brake,accel,res,set_point\n",
                argv[1]);
        fclose(f);
        return 2;
    }

    /* Same as the Python wrapper: allocate a context and initialise it once. */
    cruise_control_init_CC_design(&ctx);

    printf("cycle,throttle\n");
    while (fgets(line, sizeof line, f) != NULL) {
        int n;
        swan_float32 throttle = swan_lit_float32(0.0);

        if (line[0] == '\n' || line[0] == '\r' || line[0] == '\0') {
            continue;
        }
        n = split_csv(line, cols, MAX_COLS);
        if (n < n_header) {
            fprintf(stderr, "%s: row %d has %d columns, expected %d\n",
                    argv[1], row + 1, n, n_header);
            fclose(f);
            return 2;
        }
        row++;

        if (c_reset >= 0 && parse_bool(cols[c_reset])) {
            cruise_control_reset_CC_design(&ctx);
        }

        cruise_control_CC_design(
            (swan_float32)atof(cols[c_v]),
            (swan_float32)atof(cols[c_brake]),
            (swan_float32)atof(cols[c_accel]),
            parse_bool(cols[c_on]),
            parse_bool(cols[c_res]),
            (swan_float32)atof(cols[c_sp]),
            &throttle,
            &ctx);

        printf("%s,%.9g\n", c_cycle >= 0 ? cols[c_cycle] : "?", (double)throttle);
    }
    fclose(f);
    return 0;
}
