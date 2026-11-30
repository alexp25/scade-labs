/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "x1_TConv2D_keras_layers_F24_C24_H11_W11_Kh3_Kw3_Sh1_Sw1_Tf32.h"
#include "conv2d_5_cnn_70_10_20_KT_7_convs.h"

/* cnn_70_10_20_KT_7_convs::conv2d_5 */
void conv2d_5_cnn_70_10_20_KT_7_convs(
  /* keras_tensor_34 */
  const array_float32_24_11_11 *keras_tensor_34,
  /* keras_tensor_35 */array_float32_24_9_9 * restrict keras_tensor_35)
{
  swan_size x1;
  swan_size x2;
  swan_size x3;
  array_float32_24_9_9 x4;

  /* #4: */
  x1_TConv2D_keras_layers_F24_C24_H11_W11_Kh3_Kw3_Sh1_Sw1_Tf32(
    keras_tensor_34,
    &kernel__conv2d_5__4_cnn_70_10_20_KT_7_convs,
    &bias__conv2d_5__4_cnn_70_10_20_KT_7_convs,
    &x4);
  for (x1 = 0; x1 < 9; x1++) {
    for (x2 = 0; x2 < 9; x2++) {
      for (x3 = 0; x3 < 24; x3++) {
        if (x4[x1][x2][x3] >= swan_lit_float32(0)) {
          (*keras_tensor_35)[x1][x2][x3] = x4[x1][x2][x3];
        }
        else {
          (*keras_tensor_35)[x1][x2][x3] = swan_lit_float32(0);
        }
      }
    }
  }
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** conv2d_5_cnn_70_10_20_KT_7_convs.c
*************************************************************$ */
