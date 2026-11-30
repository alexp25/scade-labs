/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "TZeroPadding2D_keras_layers_C64_H32_W32_Pht1_Phb1_Pwl1_Pwr1_Tf32.h"

/* keras::layers::TZeroPadding2D */
void TZeroPadding2D_keras_layers_C64_H32_W32_Pht1_Phb1_Pwl1_Pwr1_Tf32(
  /* x */
  const array_float32_64_32_32 *x,
  /* y */array_float32_64_34_34 * restrict y)
{
  swan_size x1;
  swan_size x2;
  swan_size x3;
  swan_uint32 x4;
  swan_uint32 x5;
  swan_uint32 x6;

  for (x1 = 0; x1 < 34; x1++) {
    x4 = (swan_uint32) x1;
    for (x2 = 0; x2 < 34; x2++) {
      x5 = (swan_uint32) x2 - swan_lit_uint32(1);
      x6 = x4 - swan_lit_uint32(1);
      if (x6 < swan_lit_uint32(32) && x5 < swan_lit_uint32(32)) {
        swan_cp_array_float32_64(
          &(*y)[x1][x2],
          (const array_float32_64 *) &(*x)[x6][x5]);
      }
      else {
        (*y)[x1][x2][0] = swan_lit_float32(0);
        for (x3 = 1; x3 < 64; x3++) {
          (*y)[x1][x2][x3] = (*y)[x1][x2][0];
        }
      }
    }
  }
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** TZeroPadding2D_keras_layers_C64_H32_W32_Pht1_Phb1_Pwl1_Pwr1_Tf32.c
*************************************************************$ */
