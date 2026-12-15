/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_imported_functions.h"
#include "swan_sensors.h"
#include "swan_consts.h"
#include "Dense_keras_layers_N32_M1_Tf32.h"
#include "dense_1_cnn_70_10_20_KT_7_convs.h"

/* cnn_70_10_20_KT_7_convs::dense_1 */
void dense_1_cnn_70_10_20_KT_7_convs(
  /* keras_tensor_103 */
  const array_float32_32 *keras_tensor_103,
  /* keras_tensor_104 */array_float32_1 * restrict keras_tensor_104)
{
  array_float32_1 x1;

  /* #4: */
  Dense_keras_layers_N32_M1_Tf32(
    keras_tensor_103,
    &kernel__dense_1__6_cnn_70_10_20_KT_7_convs,
    &bias__dense_1__6_cnn_70_10_20_KT_7_convs,
    &x1);
  (*keras_tensor_104)[0] = swan_lit_float32(1.) / exp_c32_math(- x1[0]);
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** dense_1_cnn_70_10_20_KT_7_convs.c
*************************************************************$ */
