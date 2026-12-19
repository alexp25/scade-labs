/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#ifndef SWAN_compare_models_Supervision_H_
#define SWAN_compare_models_Supervision_H_

#include "swan_types.h"

/* Supervision::compare_models */
extern void compare_models_Supervision(
  /* cnn_score */swan_float32 cnn_score,
  /* resnet_score */swan_float32 resnet_score,
  /* threshold */swan_float32 threshold,
  /* scores_valid */swan_bool * restrict scores_valid,
  /* same_class */swan_bool * restrict same_class,
  /* cnn_class */swan_int32 * restrict cnn_class,
  /* resnet_class */swan_int32 * restrict resnet_class);



#endif /* SWAN_compare_models_Supervision_H_ */
/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** compare_models_Supervision.h
*************************************************************$ */
