/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "max_math_Tf32.h"
#include "TMaxPool2D_keras_layers_C16_H26_W26_Ph2_Pw2_Sh2_Sw2_Tf32.h"

/* keras::layers::TMaxPool2D */
void TMaxPool2D_keras_layers_C16_H26_W26_Ph2_Pw2_Sh2_Sw2_Tf32(
  /* x */
  const array_float32_16_26_26 *x,
  /* y */array_float32_16_13_13 * restrict y)
{
  swan_size x1;
  swan_size x2;
  swan_size x3;
  swan_size x4;
  swan_size x5;
  array_float32_2 x6;
  swan_uint32 x7;
  swan_uint32 x8;
  swan_uint32 x9;
  swan_uint32 x10;
  swan_uint32 x11;
  array_float32_2 x12;
  swan_uint32 x13;

  for (x1 = 0; x1 < 16; x1++) {
    for (x2 = 0; x2 < 13; x2++) {
      x13 = (swan_uint32) x2;
      for (x3 = 0; x3 < 13; x3++) {
        x8 = x13 * swan_lit_uint32(2);
        x7 = (swan_uint32) x3 * swan_lit_uint32(2);
        for (x4 = 0; x4 < 2; x4++) {
          x11 = (swan_uint32) x4;
          for (x5 = 0; x5 < 2; x5++) {
            x10 = x7 + (swan_uint32) x5;
            x9 = x8 + x11;
            if (x9 < swan_lit_uint32(26) && x10 < swan_lit_uint32(26)) {
              x12[x5] = (*x)[x9][x10][x1];
            }
            else {
              x12[x5] = swan_lit_float32(0);
            }
          }
          x6[x4] = x12[0];
          for (x5 = 0; x5 < 2; x5++) {
            x6[x4] = max_math_Tf32(x6[x4], x12[x5]);
          }
        }
        (*y)[x2][x3][x1] = x6[0];
        for (x4 = 0; x4 < 2; x4++) {
          (*y)[x2][x3][x1] = max_math_Tf32((*y)[x2][x3][x1], x6[x4]);
        }
      }
    }
  }
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** TMaxPool2D_keras_layers_C16_H26_W26_Ph2_Pw2_Sh2_Sw2_Tf32.c
*************************************************************$ */
