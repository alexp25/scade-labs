/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "TConv2D_keras_layers_F8_C1_H64_W64_Kh3_Kw3_Sh1_Sw1_Tf32.h"
#include "conv2d_cnn_70_10_20_KT_7_convs.h"

/* cnn_70_10_20_KT_7_convs::conv2d */
void conv2d_cnn_70_10_20_KT_7_convs(
  /* input_layer */
  const array_float32_1_64_64 *input_layer,
  /* keras_tensor */array_float32_8_62_62 * restrict keras_tensor)
{
  swan_size x1;
  swan_size x2;
  swan_size x3;
  array_float32_8_62_62 x4;

  /* #4: */
  TConv2D_keras_layers_F8_C1_H64_W64_Kh3_Kw3_Sh1_Sw1_Tf32(
    input_layer,
    &kernel__conv2d__6_cnn_70_10_20_KT_7_convs,
    &bias__conv2d__6_cnn_70_10_20_KT_7_convs,
    &x4);
  for (x1 = 0; x1 < 62; x1++) {
    for (x2 = 0; x2 < 62; x2++) {
      for (x3 = 0; x3 < 8; x3++) {
        if (x4[x1][x2][x3] >= swan_lit_float32(0)) {
          (*keras_tensor)[x1][x2][x3] = x4[x1][x2][x3];
        }
        else {
          (*keras_tensor)[x1][x2][x3] = swan_lit_float32(0);
        }
      }
    }
  }
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** conv2d_cnn_70_10_20_KT_7_convs.c
*************************************************************$ */
