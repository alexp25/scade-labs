/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "TConv2D_keras_layers_F8_C8_H62_W62_Kh3_Kw3_Sh1_Sw1_Tf32.h"
#include "conv2d_1_cnn_70_10_20_KT_7_convs.h"

/* cnn_70_10_20_KT_7_convs::conv2d_1 */
void conv2d_1_cnn_70_10_20_KT_7_convs(
  /* keras_tensor_1 */
  const array_float32_8_62_62 *keras_tensor_1,
  /* keras_tensor_2 */array_float32_8_60_60 * restrict keras_tensor_2)
{
  swan_size x1;
  swan_size x2;
  swan_size x3;
  array_float32_8_60_60 x4;

  /* #4: */
  TConv2D_keras_layers_F8_C8_H62_W62_Kh3_Kw3_Sh1_Sw1_Tf32(
    keras_tensor_1,
    &kernel__conv2d_1__4_cnn_70_10_20_KT_7_convs,
    &bias__conv2d_1__4_cnn_70_10_20_KT_7_convs,
    &x4);
  for (x1 = 0; x1 < 60; x1++) {
    for (x2 = 0; x2 < 60; x2++) {
      for (x3 = 0; x3 < 8; x3++) {
        if (x4[x1][x2][x3] >= swan_lit_float32(0)) {
          (*keras_tensor_2)[x1][x2][x3] = x4[x1][x2][x3];
        }
        else {
          (*keras_tensor_2)[x1][x2][x3] = swan_lit_float32(0);
        }
      }
    }
  }
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** conv2d_1_cnn_70_10_20_KT_7_convs.c
*************************************************************$ */
