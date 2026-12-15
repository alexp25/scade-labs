/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_imported_functions.h"
#include "swan_sensors.h"
#include "swan_consts.h"
#include "Dense_keras_layers_N32_M1_Tf32.h"
#include "dense_1_resnet50_murmur_detection.h"

/* resnet50_murmur_detection::dense_1 */
void dense_1_resnet50_murmur_detection(
  /* keras_tensor_44 */
  const array_float32_32 *keras_tensor_44,
  /* keras_tensor_46 */array_float32_1 * restrict keras_tensor_46)
{
  array_float32_1 x1;

  /* #4: */
  Dense_keras_layers_N32_M1_Tf32(
    keras_tensor_44,
    &kernel__dense_1__8_resnet50_murmur_detection,
    &bias__dense_1__8_resnet50_murmur_detection,
    &x1);
  (*keras_tensor_46)[0] = swan_lit_float32(1.) / exp_c32_math(- x1[0]);
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** dense_1_resnet50_murmur_detection.c
*************************************************************$ */
