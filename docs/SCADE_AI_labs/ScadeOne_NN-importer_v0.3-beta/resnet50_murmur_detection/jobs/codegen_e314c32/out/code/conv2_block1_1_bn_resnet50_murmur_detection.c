/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "x1_BatchNorm3D_keras_layers_C64_H16_W16_Tf32.h"
#include "conv2_block1_1_bn_resnet50_murmur_detection.h"

/* resnet50_murmur_detection::conv2_block1_1_bn */
void conv2_block1_1_bn_resnet50_murmur_detection(
  /* keras_tensor_13 */
  const array_float32_64_16_16 *keras_tensor_13,
  /* keras_tensor_15 */array_float32_64_16_16 * restrict keras_tensor_15)
{
  /* #0: */
  x1_BatchNorm3D_keras_layers_C64_H16_W16_Tf32(
    keras_tensor_13,
    &gamma__conv2_block1_1_bn__3_resnet50_murmur_detection,
    &beta__conv2_block1_1_bn__3_resnet50_murmur_detection,
    &moving_mean__conv2_block1_1_bn__3_resnet50_murmur_detection,
    &moving_variance__conv2_block1_1_bn__3_resnet50_murmur_detection,
    swan_lit_float32(1.001e-05),
    keras_tensor_15);
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** conv2_block1_1_bn_resnet50_murmur_detection.c
*************************************************************$ */
