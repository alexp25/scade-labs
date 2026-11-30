/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "TConv2D_keras_layers_F256_C64_H16_W16_Kh1_Kw1_Sh1_Sw1_Tf32.h"

/* keras::layers::TConv2D */
void TConv2D_keras_layers_F256_C64_H16_W16_Kh1_Kw1_Sh1_Sw1_Tf32(
  /* x */
  const array_float32_64_16_16 *x,
  /* kernel */
  const array_float32_1_1_64_256 *kernel,
  /* bias */
  const array_float32_256 *bias,
  /* y */array_float32_256_16_16 * restrict y)
{
  swan_size x1;
  swan_size x2;
  swan_size x3;
  swan_size x4;
  swan_uint32 x5;
  swan_uint32 x6;

  for (x1 = 0; x1 < 256; x1++) {
    for (x2 = 0; x2 < 16; x2++) {
      x6 = (swan_uint32) x2;
      for (x3 = 0; x3 < 16; x3++) {
        x5 = (swan_uint32) x3;
        (*y)[x2][x3][x1] = (*bias)[x1];
        for (x4 = 0; x4 < 64; x4++) {
          (*y)[x2][x3][x1] = (*y)[x2][x3][x1] + (*x)[x6][x5][x4] *
            (*kernel)[x1][x4][0][0];
        }
      }
    }
  }
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** TConv2D_keras_layers_F256_C64_H16_W16_Kh1_Kw1_Sh1_Sw1_Tf32.c
*************************************************************$ */
