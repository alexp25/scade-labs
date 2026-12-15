/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "Dense_keras_layers_N128_M32_Tf32.h"
#include "dense_resnet50_murmur_detection.h"

/* resnet50_murmur_detection::dense */
void dense_resnet50_murmur_detection(
  /* keras_tensor_42 */
  const array_float32_128 *keras_tensor_42,
  /* keras_tensor_44 */array_float32_32 * restrict keras_tensor_44)
{
  swan_size x1;
  array_float32_32 x2;

  /* #4: */
  Dense_keras_layers_N128_M32_Tf32(
    keras_tensor_42,
    &kernel__dense__8_resnet50_murmur_detection,
    &bias__dense__8_resnet50_murmur_detection,
    &x2);
  for (x1 = 0; x1 < 32; x1++) {
    if (x2[x1] >= swan_lit_float32(0)) {
      (*keras_tensor_44)[x1] = x2[x1];
    }
    else {
      (*keras_tensor_44)[x1] = swan_lit_float32(0);
    }
  }
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** dense_resnet50_murmur_detection.c
*************************************************************$ */
