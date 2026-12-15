/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "x2_BatchNorm3D_keras_layers_C64_H32_W32_Tf32.h"
#include "conv1_bn_resnet50_murmur_detection.h"

/* resnet50_murmur_detection::conv1_bn */
void conv1_bn_resnet50_murmur_detection(
  /* keras_tensor_3 */
  const array_float32_64_32_32 *keras_tensor_3,
  /* keras_tensor_5 */array_float32_64_32_32 * restrict keras_tensor_5)
{
  /* #0: */
  x2_BatchNorm3D_keras_layers_C64_H32_W32_Tf32(
    keras_tensor_3,
    &gamma__conv1_bn__3_resnet50_murmur_detection,
    &beta__conv1_bn__3_resnet50_murmur_detection,
    &moving_mean__conv1_bn__3_resnet50_murmur_detection,
    &moving_variance__conv1_bn__3_resnet50_murmur_detection,
    swan_lit_float32(1.001e-05),
    keras_tensor_5);
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** conv1_bn_resnet50_murmur_detection.c
*************************************************************$ */
