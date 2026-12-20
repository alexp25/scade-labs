/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "compare_models_Supervision.h"

/* Supervision::compare_models */
void compare_models_Supervision(
  /* cnn_score */swan_float32 cnn_score,
  /* resnet_score */swan_float32 resnet_score,
  /* threshold */swan_float32 threshold,
  /* scores_valid */swan_bool * restrict scores_valid,
  /* same_class */swan_bool * restrict same_class,
  /* cnn_class */swan_int32 * restrict cnn_class,
  /* resnet_class */swan_int32 * restrict resnet_class)
{
  if (cnn_score >= threshold) {
    *cnn_class = swan_lit_int32(1);
  }
  else {
    *cnn_class = swan_lit_int32(0);
  }
  if (resnet_score >= threshold) {
    *resnet_class = swan_lit_int32(1);
  }
  else {
    *resnet_class = swan_lit_int32(0);
  }
  *same_class = *cnn_class == *resnet_class;
  *scores_valid = cnn_score >= swan_lit_float32(0.0) && cnn_score <=
    swan_lit_float32(1.0) && (resnet_score >= swan_lit_float32(0.0) &&
      resnet_score <= swan_lit_float32(1.0)) && (threshold >= swan_lit_float32(
        0.0) && threshold <= swan_lit_float32(1.0));
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** compare_models_Supervision.c
*************************************************************$ */
