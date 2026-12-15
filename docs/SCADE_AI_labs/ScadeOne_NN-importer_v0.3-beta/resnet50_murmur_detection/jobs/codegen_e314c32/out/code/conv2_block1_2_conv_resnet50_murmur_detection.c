/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "TPConv2D_keras_layers_F64_C64_H16_W16_Kh3_Kw3_Sh1_Sw1_Ph2_Pw2_Tf32.h"
#include "conv2_block1_2_conv_resnet50_murmur_detection.h"

/* resnet50_murmur_detection::conv2_block1_2_conv */
void conv2_block1_2_conv_resnet50_murmur_detection(
  /* keras_tensor_17 */
  const array_float32_64_16_16 *keras_tensor_17,
  /* keras_tensor_19 */array_float32_64_16_16 * restrict keras_tensor_19)
{
  /* #4: */
  TPConv2D_keras_layers_F64_C64_H16_W16_Kh3_Kw3_Sh1_Sw1_Ph2_Pw2_Tf32(
    keras_tensor_17,
    &kernel__conv2_block1_2_conv__3_resnet50_murmur_detection,
    &bias__conv2_block1_2_conv__3_resnet50_murmur_detection,
    keras_tensor_19);
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** conv2_block1_2_conv_resnet50_murmur_detection.c
*************************************************************$ */
