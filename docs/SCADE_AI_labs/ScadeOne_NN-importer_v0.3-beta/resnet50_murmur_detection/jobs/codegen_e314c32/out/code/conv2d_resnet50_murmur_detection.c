/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "TConv2D_keras_layers_F8_C256_H16_W16_Kh1_Kw1_Sh1_Sw1_Tf32.h"
#include "conv2d_resnet50_murmur_detection.h"

/* resnet50_murmur_detection::conv2d */
void conv2d_resnet50_murmur_detection(
  /* keras_tensor_36 */
  const array_float32_256_16_16 *keras_tensor_36,
  /* keras_tensor_38 */array_float32_8_16_16 * restrict keras_tensor_38)
{
  swan_size x1;
  swan_size x2;
  swan_size x3;
  array_float32_8_16_16 x4;

  /* #4: */
  TConv2D_keras_layers_F8_C256_H16_W16_Kh1_Kw1_Sh1_Sw1_Tf32(
    keras_tensor_36,
    &kernel__conv2d__8_resnet50_murmur_detection,
    &bias__conv2d__8_resnet50_murmur_detection,
    &x4);
  for (x1 = 0; x1 < 16; x1++) {
    for (x2 = 0; x2 < 16; x2++) {
      for (x3 = 0; x3 < 8; x3++) {
        if (x4[x1][x2][x3] >= swan_lit_float32(0)) {
          (*keras_tensor_38)[x1][x2][x3] = x4[x1][x2][x3];
        }
        else {
          (*keras_tensor_38)[x1][x2][x3] = swan_lit_float32(0);
        }
      }
    }
  }
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** conv2d_resnet50_murmur_detection.c
*************************************************************$ */
