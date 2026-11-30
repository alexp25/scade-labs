/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "x3_TConv2D_keras_layers_F64_C3_H70_W70_Kh7_Kw7_Sh2_Sw2_Tf32.h"
#include "conv1_conv_resnet50_murmur_detection.h"

/* resnet50_murmur_detection::conv1_conv */
void conv1_conv_resnet50_murmur_detection(
  /* keras_tensor_1 */
  const array_float32_3_70_70 *keras_tensor_1,
  /* keras_tensor_3 */array_float32_64_32_32 * restrict keras_tensor_3)
{
  /* #4: */
  x3_TConv2D_keras_layers_F64_C3_H70_W70_Kh7_Kw7_Sh2_Sw2_Tf32(
    keras_tensor_1,
    &kernel__conv1_conv__3_resnet50_murmur_detection,
    &bias__conv1_conv__3_resnet50_murmur_detection,
    keras_tensor_3);
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** conv1_conv_resnet50_murmur_detection.c
*************************************************************$ */
