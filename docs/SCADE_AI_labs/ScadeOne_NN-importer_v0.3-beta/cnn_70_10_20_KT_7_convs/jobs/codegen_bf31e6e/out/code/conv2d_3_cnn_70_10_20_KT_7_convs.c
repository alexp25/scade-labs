/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "TConv2D_keras_layers_F16_C16_H28_W28_Kh3_Kw3_Sh1_Sw1_Tf32.h"
#include "conv2d_3_cnn_70_10_20_KT_7_convs.h"

/* cnn_70_10_20_KT_7_convs::conv2d_3 */
void conv2d_3_cnn_70_10_20_KT_7_convs(
  /* keras_tensor_13 */
  const array_float32_16_28_28 *keras_tensor_13,
  /* keras_tensor_14 */array_float32_16_26_26 * restrict keras_tensor_14)
{
  swan_size x1;
  swan_size x2;
  swan_size x3;
  array_float32_16_26_26 x4;

  /* #4: */
  TConv2D_keras_layers_F16_C16_H28_W28_Kh3_Kw3_Sh1_Sw1_Tf32(
    keras_tensor_13,
    &kernel__conv2d_3__4_cnn_70_10_20_KT_7_convs,
    &bias__conv2d_3__4_cnn_70_10_20_KT_7_convs,
    &x4);
  for (x1 = 0; x1 < 26; x1++) {
    for (x2 = 0; x2 < 26; x2++) {
      for (x3 = 0; x3 < 16; x3++) {
        if (x4[x1][x2][x3] >= swan_lit_float32(0)) {
          (*keras_tensor_14)[x1][x2][x3] = x4[x1][x2][x3];
        }
        else {
          (*keras_tensor_14)[x1][x2][x3] = swan_lit_float32(0);
        }
      }
    }
  }
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** conv2d_3_cnn_70_10_20_KT_7_convs.c
*************************************************************$ */
