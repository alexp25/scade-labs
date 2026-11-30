/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "x3_TConv2D_keras_layers_F64_C3_H70_W70_Kh7_Kw7_Sh2_Sw2_Tf32.h"

/* keras::layers::TConv2D */
void x3_TConv2D_keras_layers_F64_C3_H70_W70_Kh7_Kw7_Sh2_Sw2_Tf32(
  /* x */
  const array_float32_3_70_70 *x,
  /* kernel */
  const array_float32_7_7_3_64 *kernel,
  /* bias */
  const array_float32_64 *bias,
  /* y */array_float32_64_32_32 * restrict y)
{
  swan_size x1;
  swan_size x2;
  swan_size x3;
  swan_size x4;
  swan_size x5;
  swan_size x6;
  swan_uint32 x7;
  swan_uint32 x8;
  swan_uint32 x9;
  swan_float32 x10;
  swan_uint32 x11;
  swan_uint32 x12;
  swan_uint32 x13;

  for (x1 = 0; x1 < 64; x1++) {
    for (x2 = 0; x2 < 32; x2++) {
      x13 = (swan_uint32) x2;
      for (x3 = 0; x3 < 32; x3++) {
        x8 = (swan_uint32) x3 * swan_lit_uint32(2);
        x7 = x13 * swan_lit_uint32(2);
        (*y)[x2][x3][x1] = (*bias)[x1];
        for (x4 = 0; x4 < 3; x4++) {
          for (x5 = 0; x5 < 7; x5++) {
            x9 = (swan_uint32) x5;
            for (x6 = 0; x6 < 7; x6++) {
              x11 = x8 + (swan_uint32) x6;
              x12 = x7 + x9;
              if (x12 < swan_lit_uint32(70) && x11 < swan_lit_uint32(70)) {
                x10 = (*x)[x12][x11][x4];
              }
              else {
                x10 = swan_lit_float32(0);
              }
              (*y)[x2][x3][x1] = (*y)[x2][x3][x1] + x10 * (*kernel)[x1][x4][x5][x6];
            }
          }
        }
      }
    }
  }
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** x3_TConv2D_keras_layers_F64_C3_H70_W70_Kh7_Kw7_Sh2_Sw2_Tf32.c
*************************************************************$ */
