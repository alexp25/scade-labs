/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "Dense_keras_layers_N216_M32_Tf32.h"
#include "dense_cnn_70_10_20_KT_7_convs.h"

/* cnn_70_10_20_KT_7_convs::dense */
void dense_cnn_70_10_20_KT_7_convs(
  /* keras_tensor_76 */
  const array_float32_216 *keras_tensor_76,
  /* keras_tensor_77 */array_float32_32 * restrict keras_tensor_77)
{
  swan_size x1;
  array_float32_32 x2;

  /* #4: */
  Dense_keras_layers_N216_M32_Tf32(
    keras_tensor_76,
    &kernel__dense__6_cnn_70_10_20_KT_7_convs,
    &bias__dense__6_cnn_70_10_20_KT_7_convs,
    &x2);
  for (x1 = 0; x1 < 32; x1++) {
    if (x2[x1] >= swan_lit_float32(0)) {
      (*keras_tensor_77)[x1] = x2[x1];
    }
    else {
      (*keras_tensor_77)[x1] = swan_lit_float32(0);
    }
  }
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** dense_cnn_70_10_20_KT_7_convs.c
*************************************************************$ */
