/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "x2_TConv2D_keras_layers_F24_C16_H13_W13_Kh3_Kw3_Sh1_Sw1_Tf32.h"

/* keras::layers::TConv2D */
void x2_TConv2D_keras_layers_F24_C16_H13_W13_Kh3_Kw3_Sh1_Sw1_Tf32(
  /* x */
  const array_float32_16_13_13 *x,
  /* kernel */
  const array_float32_3_3_16_24 *kernel,
  /* bias */
  const array_float32_24 *bias,
  /* y */array_float32_24_11_11 * restrict y)
{
  swan_size x1;
  swan_size x2;
  swan_size x3;
  swan_size x4;
  swan_size x5;
  swan_size x6;
  swan_uint32 x7;
  swan_uint32 x8;
  swan_float32 x9;
  swan_uint32 x10;
  swan_uint32 x11;
  swan_uint32 x12;

  for (x1 = 0; x1 < 24; x1++) {
    for (x2 = 0; x2 < 11; x2++) {
      x12 = (swan_uint32) x2;
      for (x3 = 0; x3 < 11; x3++) {
        x7 = (swan_uint32) x3;
        (*y)[x2][x3][x1] = (*bias)[x1];
        for (x4 = 0; x4 < 16; x4++) {
          for (x5 = 0; x5 < 3; x5++) {
            x8 = (swan_uint32) x5;
            for (x6 = 0; x6 < 3; x6++) {
              x10 = x7 + (swan_uint32) x6;
              x11 = x12 + x8;
              if (x11 < swan_lit_uint32(13) && x10 < swan_lit_uint32(13)) {
                x9 = (*x)[x11][x10][x4];
              }
              else {
                x9 = swan_lit_float32(0);
              }
              (*y)[x2][x3][x1] = (*y)[x2][x3][x1] + x9 * (*kernel)[x1][x4][x5][x6];
            }
          }
        }
      }
    }
  }
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** x2_TConv2D_keras_layers_F24_C16_H13_W13_Kh3_Kw3_Sh1_Sw1_Tf32.c
*************************************************************$ */
