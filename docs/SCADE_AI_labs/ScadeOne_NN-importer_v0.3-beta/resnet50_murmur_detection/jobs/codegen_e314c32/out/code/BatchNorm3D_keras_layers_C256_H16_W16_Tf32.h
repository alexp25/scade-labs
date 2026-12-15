/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#ifndef SWAN_BatchNorm3D_keras_layers_C256_H16_W16_Tf32_H_
#define SWAN_BatchNorm3D_keras_layers_C256_H16_W16_Tf32_H_

#include "swan_types.h"

/* keras::layers::BatchNorm3D */
extern void BatchNorm3D_keras_layers_C256_H16_W16_Tf32(
  /* x */
  const array_float32_256_16_16 *x,
  /* scale */
  const array_float32_256 *scale,
  /* offset */
  const array_float32_256 *offset,
  /* mean */
  const array_float32_256 *mean,
  /* variance */
  const array_float32_256 *variance,
  /* epsilon */swan_float32 epsilon,
  /* y */array_float32_256_16_16 * restrict y);



#endif /* SWAN_BatchNorm3D_keras_layers_C256_H16_W16_Tf32_H_ */
/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** BatchNorm3D_keras_layers_C256_H16_W16_Tf32.h
*************************************************************$ */
