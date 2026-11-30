/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "TConv2D_keras_layers_F256_C64_H16_W16_Kh1_Kw1_Sh1_Sw1_Tf32.h"
#include "conv2_block1_0_conv_resnet50_murmur_detection.h"

/* resnet50_murmur_detection::conv2_block1_0_conv */
void conv2_block1_0_conv_resnet50_murmur_detection(
  /* keras_tensor_11 */
  const array_float32_64_16_16 *keras_tensor_11,
  /* keras_tensor_25 */array_float32_256_16_16 * restrict keras_tensor_25)
{
  /* #4: */
  TConv2D_keras_layers_F256_C64_H16_W16_Kh1_Kw1_Sh1_Sw1_Tf32(
    keras_tensor_11,
    &kernel__conv2_block1_0_conv__3_resnet50_murmur_detection,
    &bias__conv2_block1_0_conv__3_resnet50_murmur_detection,
    keras_tensor_25);
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** conv2_block1_0_conv_resnet50_murmur_detection.c
*************************************************************$ */
