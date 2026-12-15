/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "half_math_Tui32.h"
#include "TPConv2D_keras_layers_F64_C64_H16_W16_Kh3_Kw3_Sh1_Sw1_Ph2_Pw2_Tf32.h"

/* keras::layers::TPConv2D */
void TPConv2D_keras_layers_F64_C64_H16_W16_Kh3_Kw3_Sh1_Sw1_Ph2_Pw2_Tf32(
  /* x */
  const array_float32_64_16_16 *x,
  /* kernel */
  const array_float32_3_3_64_64 *kernel,
  /* bias */
  const array_float32_64 *bias,
  /* y */array_float32_64_16_16 * restrict y)
{
  swan_size x1;
  swan_size x2;
  swan_size x3;
  swan_size x4;
  swan_size x5;
  swan_size x6;
  array_float32_18_18_64 x7;
  swan_float32 x8;
  swan_uint32 x9;
  swan_uint32 x10;
  swan_uint32 x11;
  swan_uint32 x12;
  swan_uint32 x13;
  swan_uint32 x14;
  swan_float32 x15;
  swan_uint32 x16;
  swan_uint32 x17;
  swan_uint32 x18;

  x8 = swan_lit_float32(0);
  for (x1 = 0; x1 < 64; x1++) {
    x9 = half_math_Tui32(swan_lit_uint32(2));
    for (x2 = 0; x2 < 18; x2++) {
      x12 = (swan_uint32) x2;
      for (x3 = 0; x3 < 18; x3++) {
        x11 = (swan_uint32) x3 - x9;
        x10 = x12 - x9;
        if (x10 < swan_lit_uint32(16) && x11 < swan_lit_uint32(16)) {
          x7[x1][x2][x3] = (*x)[x10][x11][x1];
        }
        else {
          x7[x1][x2][x3] = x8;
        }
      }
    }
  }
  for (x1 = 0; x1 < 64; x1++) {
    for (x2 = 0; x2 < 16; x2++) {
      x18 = (swan_uint32) x2;
      for (x3 = 0; x3 < 16; x3++) {
        x13 = (swan_uint32) x3;
        (*y)[x2][x3][x1] = (*bias)[x1];
        for (x4 = 0; x4 < 64; x4++) {
          for (x5 = 0; x5 < 3; x5++) {
            x14 = (swan_uint32) x5;
            for (x6 = 0; x6 < 3; x6++) {
              x16 = x13 + (swan_uint32) x6;
              x17 = x18 + x14;
              if (x17 < swan_lit_uint32(18) && x16 < swan_lit_uint32(18)) {
                x15 = x7[x4][x17][x16];
              }
              else {
                x15 = swan_lit_float32(0);
              }
              (*y)[x2][x3][x1] = (*y)[x2][x3][x1] + x15 * (*kernel)[x1][x4][x5][x6];
            }
          }
        }
      }
    }
  }
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** TPConv2D_keras_layers_F64_C64_H16_W16_Kh3_Kw3_Sh1_Sw1_Ph2_Pw2_Tf32.c
*************************************************************$ */
