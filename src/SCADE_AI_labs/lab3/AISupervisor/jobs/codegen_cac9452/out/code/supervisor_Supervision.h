/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#ifndef SWAN_supervisor_Supervision_H_
#define SWAN_supervisor_Supervision_H_

#include "swan_types.h"

typedef struct Ctx_supervisor_Supervision {
  SSM_ST_SSM1 mem1;
} outC_supervisor_Supervision;

/* Supervision::supervisor */
extern void supervisor_Supervision(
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
  outC_supervisor_Supervision * restrict outC);

#ifndef SWAN_NO_EXTERN_CALL_TO_RESET
extern void supervisor_reset_Supervision(
  outC_supervisor_Supervision * restrict outC);
#endif /* SWAN_NO_EXTERN_CALL_TO_RESET */

#ifndef SWAN_USER_DEFINED_INIT
extern void supervisor_init_Supervision(
  outC_supervisor_Supervision * restrict outC);
#endif /* SWAN_USER_DEFINED_INIT */



#endif /* SWAN_supervisor_Supervision_H_ */
/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** supervisor_Supervision.h
*************************************************************$ */
