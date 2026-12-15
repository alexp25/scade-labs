/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "x4_TZeroPadding2D_keras_layers_C3_H64_W64_Pht3_Phb3_Pwl3_Pwr3_Tf32.h"

/* keras::layers::TZeroPadding2D */
void x4_TZeroPadding2D_keras_layers_C3_H64_W64_Pht3_Phb3_Pwl3_Pwr3_Tf32(
  /* x */
  const array_float32_3_64_64 *x,
  /* y */array_float32_3_70_70 * restrict y)
{
  swan_size x1;
  swan_size x2;
  swan_size x3;
  swan_uint32 x4;
  swan_uint32 x5;
  swan_uint32 x6;

  for (x1 = 0; x1 < 70; x1++) {
    x4 = (swan_uint32) x1;
    for (x2 = 0; x2 < 70; x2++) {
      x5 = (swan_uint32) x2 - swan_lit_uint32(3);
      x6 = x4 - swan_lit_uint32(3);
      if (x6 < swan_lit_uint32(64) && x5 < swan_lit_uint32(64)) {
        swan_cp_array_float32_3(&(*y)[x1][x2], (const array_float32_3 *) &(*x)[x6][x5]);
      }
      else {
        (*y)[x1][x2][0] = swan_lit_float32(0);
        for (x3 = 1; x3 < 3; x3++) {
          (*y)[x1][x2][x3] = (*y)[x1][x2][0];
        }
      }
    }
  }
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** x4_TZeroPadding2D_keras_layers_C3_H64_W64_Pht3_Phb3_Pwl3_Pwr3_Tf32.c
*************************************************************$ */
