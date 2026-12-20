/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "compare_models_Supervision.h"
#include "supervisor_Supervision.h"

/* Supervision::supervisor */
void supervisor_Supervision(
  /* request */swan_bool request,
  /* reset */swan_bool reset,
  /* acknowledge */swan_bool acknowledge,
  /* pair_ready */swan_bool pair_ready,
  /* worker_error */swan_bool worker_error,
  /* timed_out */swan_bool timed_out,
  /* cnn_score */swan_float32 cnn_score,
  /* resnet_score */swan_float32 resnet_score,
  /* threshold */swan_float32 threshold,
  /* state_code */swan_int32 * restrict state_code,
  /* start_analysis */swan_bool * restrict start_analysis,
  /* busy */swan_bool * restrict busy,
  /* result_valid */swan_bool * restrict result_valid,
  /* class_id */swan_int32 * restrict class_id,
  /* disagreement */swan_bool * restrict disagreement,
  /* error_code */swan_int32 * restrict error_code,
  outC_supervisor_Supervision * restrict outC)
{
  swan_bool x1;
  swan_bool x2;
  SSM_ST_SSM1 x3;
  swan_bool x4;
  swan_bool x5;
  swan_bool x6;
  swan_int32 x7;

  /* #1: */
  compare_models_Supervision(
    cnn_score,
    resnet_score,
    threshold,
    &x1,
    &x2,
    class_id,
    &x7);
  switch (outC->mem1) {
    case SSM_st_ERROR_SSM1 :
      if (reset) {
        x3 = SSM_st_IDLE_SSM1;
      }
      else if (acknowledge) {
        x3 = SSM_st_IDLE_SSM1;
      }
      else {
        x3 = SSM_st_ERROR_SSM1;
      }
      break;
    case SSM_st_DISAGREEMENT_SSM1 :
      if (reset) {
        x3 = SSM_st_IDLE_SSM1;
      }
      else if (acknowledge) {
        x3 = SSM_st_IDLE_SSM1;
      }
      else {
        x3 = SSM_st_DISAGREEMENT_SSM1;
      }
      break;
    case SSM_st_ACCEPTED_SSM1 :
      if (reset) {
        x3 = SSM_st_IDLE_SSM1;
      }
      else if (acknowledge) {
        x3 = SSM_st_IDLE_SSM1;
      }
      else {
        x3 = SSM_st_ACCEPTED_SSM1;
      }
      break;
    case SSM_st_WAITING_SSM1 :
      x5 = pair_ready && x1 && !x2;
      x4 = pair_ready && x1 && x2;
      if (reset) {
        x3 = SSM_st_IDLE_SSM1;
      }
      else if (worker_error) {
        x3 = SSM_st_ERROR_SSM1;
      }
      else if (x5) {
        x3 = SSM_st_DISAGREEMENT_SSM1;
      }
      else if (x4) {
        x3 = SSM_st_ACCEPTED_SSM1;
      }
      else {
        x3 = SSM_st_WAITING_SSM1;
      }
      break;
    case SSM_st_STARTING_SSM1 :
      if (reset) {
        x3 = SSM_st_IDLE_SSM1;
      }
      else {
        x3 = SSM_st_STARTING_SSM1;
      }
      break;
    case SSM_st_IDLE_SSM1 :
      x3 = SSM_st_IDLE_SSM1;
      break;
    default :
      /* this default branch is unreachable */
      break;
  }
  switch (x3) {
    case SSM_st_ERROR_SSM1 :
      if (worker_error) {
        *error_code = swan_lit_int32(1);
      }
      else if (timed_out) {
        *error_code = swan_lit_int32(2);
      }
      else {
        *error_code = swan_lit_int32(3);
      }
      *disagreement = swan_false;
      *class_id = - swan_lit_int32(1);
      *result_valid = swan_false;
      *busy = swan_false;
      *start_analysis = swan_false;
      *state_code = swan_lit_int32(5);
      outC->mem1 = SSM_st_ERROR_SSM1;
      break;
    case SSM_st_DISAGREEMENT_SSM1 :
      *error_code = swan_lit_int32(0);
      *disagreement = swan_true;
      *class_id = - swan_lit_int32(1);
      *result_valid = swan_false;
      *busy = swan_false;
      *start_analysis = swan_false;
      *state_code = swan_lit_int32(4);
      outC->mem1 = SSM_st_DISAGREEMENT_SSM1;
      break;
    case SSM_st_ACCEPTED_SSM1 :
      *error_code = swan_lit_int32(0);
      *disagreement = swan_false;
      *result_valid = swan_true;
      *busy = swan_false;
      *start_analysis = swan_false;
      *state_code = swan_lit_int32(3);
      outC->mem1 = SSM_st_ACCEPTED_SSM1;
      break;
    case SSM_st_WAITING_SSM1 :
      *error_code = swan_lit_int32(0);
      *disagreement = swan_false;
      *class_id = - swan_lit_int32(1);
      *result_valid = swan_false;
      *busy = swan_true;
      *start_analysis = swan_false;
      *state_code = swan_lit_int32(2);
      if (timed_out) {
        outC->mem1 = SSM_st_ERROR_SSM1;
      }
      else if (pair_ready && !x1) {
        outC->mem1 = SSM_st_ERROR_SSM1;
      }
      else {
        outC->mem1 = SSM_st_WAITING_SSM1;
      }
      break;
    case SSM_st_STARTING_SSM1 :
      *error_code = swan_lit_int32(0);
      *disagreement = swan_false;
      *class_id = - swan_lit_int32(1);
      *result_valid = swan_false;
      *busy = swan_true;
      *start_analysis = swan_true;
      *state_code = swan_lit_int32(1);
      outC->mem1 = SSM_st_WAITING_SSM1;
      break;
    case SSM_st_IDLE_SSM1 :
      *error_code = swan_lit_int32(0);
      *disagreement = swan_false;
      *class_id = - swan_lit_int32(1);
      *result_valid = swan_false;
      *busy = swan_false;
      *start_analysis = swan_false;
      *state_code = swan_lit_int32(0);
      switch (outC->mem1) {
        case SSM_st_ERROR_SSM1 :
          x6 = reset || acknowledge;
          break;
        case SSM_st_DISAGREEMENT_SSM1 :
          x6 = reset || acknowledge;
          break;
        case SSM_st_ACCEPTED_SSM1 :
          x6 = reset || acknowledge;
          break;
        case SSM_st_WAITING_SSM1 :
          x6 = reset || (worker_error || (x5 || x4));
          break;
        case SSM_st_STARTING_SSM1 :
          x6 = reset;
          break;
        case SSM_st_IDLE_SSM1 :
          x6 = reset;
          break;
        default :
          /* this default branch is unreachable */
          break;
      }
      if (x6) {
        outC->mem1 = SSM_st_IDLE_SSM1;
      }
      else if (request) {
        outC->mem1 = SSM_st_STARTING_SSM1;
      }
      else {
        outC->mem1 = SSM_st_IDLE_SSM1;
      }
      break;
    default :
      /* this default branch is unreachable */
      break;
  }
}

#ifndef SWAN_USER_DEFINED_INIT
void supervisor_init_Supervision(outC_supervisor_Supervision * restrict outC)
{
  outC->mem1 = SSM_st_IDLE_SSM1;
}
#endif /* SWAN_USER_DEFINED_INIT */


#ifndef SWAN_NO_EXTERN_CALL_TO_RESET
void supervisor_reset_Supervision(outC_supervisor_Supervision * restrict outC)
{
  outC->mem1 = SSM_st_IDLE_SSM1;
}
#endif /* SWAN_NO_EXTERN_CALL_TO_RESET */




/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** supervisor_Supervision.c
*************************************************************$ */
