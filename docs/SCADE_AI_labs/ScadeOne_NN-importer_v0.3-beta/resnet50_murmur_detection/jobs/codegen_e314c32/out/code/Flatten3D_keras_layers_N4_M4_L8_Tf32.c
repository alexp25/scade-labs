/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "Flatten3D_keras_layers_N4_M4_L8_Tf32.h"

/* keras::layers::Flatten3D */
void Flatten3D_keras_layers_N4_M4_L8_Tf32(
  /* x */
  const array_float32_8_4_4 *x,
  /* y */array_float32_128 * restrict y)
{
  swan_size x1;
  swan_int64 x2;

  for (x1 = 0; x1 < 128; x1++) {
    x2 = (swan_int64) x1;
    (*y)[x1] = (*x)[x2 / swan_lit_int64(32)][x2 / swan_lit_int64(8) %
      swan_lit_int64(4)][x2 % swan_lit_int64(8)];
  }
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Flatten3D_keras_layers_N4_M4_L8_Tf32.c
*************************************************************$ */
