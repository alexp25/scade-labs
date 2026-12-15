/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "dense_1_cnn_70_10_20_KT_7_convs.h"
#include "dense_cnn_70_10_20_KT_7_convs.h"
#include "Flatten3D_keras_layers_N3_M3_L24_Tf32.h"
#include "TMaxPool2D_keras_layers_C24_H7_W7_Ph2_Pw2_Sh2_Sw2_Tf32.h"
#include "conv2d_6_cnn_70_10_20_KT_7_convs.h"
#include "conv2d_5_cnn_70_10_20_KT_7_convs.h"
#include "conv2d_4_cnn_70_10_20_KT_7_convs.h"
#include "TMaxPool2D_keras_layers_C16_H26_W26_Ph2_Pw2_Sh2_Sw2_Tf32.h"
#include "conv2d_3_cnn_70_10_20_KT_7_convs.h"
#include "conv2d_2_cnn_70_10_20_KT_7_convs.h"
#include "TMaxPool2D_keras_layers_C8_H60_W60_Ph2_Pw2_Sh2_Sw2_Tf32.h"
#include "conv2d_1_cnn_70_10_20_KT_7_convs.h"
#include "conv2d_cnn_70_10_20_KT_7_convs.h"
#include "cnn_70_10_20_KT_7_convs_cnn_70_10_20_KT_7_convs.h"

/* cnn_70_10_20_KT_7_convs::cnn_70_10_20_KT_7_convs */
void cnn_70_10_20_KT_7_convs_cnn_70_10_20_KT_7_convs(
  /* input_layer */
  const array_float32_1_64_64 *input_layer,
  /* keras_tensor_104 */array_float32_1 * restrict keras_tensor_104)
{
  array_float32_32 x1;
  array_float32_216 x2;
  array_float32_24_3_3 x3;
  array_float32_24_7_7 x4;
  array_float32_24_9_9 x5;
  array_float32_24_11_11 x6;
  array_float32_16_13_13 x7;
  array_float32_16_26_26 x8;
  array_float32_16_28_28 x9;
  array_float32_8_30_30 x10;
  array_float32_8_60_60 x11;
  array_float32_8_62_62 x12;

  /* $conv2d: */ conv2d_cnn_70_10_20_KT_7_convs(input_layer, &x12);
  /* $conv2d_1: */
  conv2d_1_cnn_70_10_20_KT_7_convs((const array_float32_8_62_62 *) &x12, &x11);
  /* $max_pooling2d: */
  TMaxPool2D_keras_layers_C8_H60_W60_Ph2_Pw2_Sh2_Sw2_Tf32(
    (const array_float32_8_60_60 *) &x11,
    &x10);
  /* $conv2d_2: */
  conv2d_2_cnn_70_10_20_KT_7_convs((const array_float32_8_30_30 *) &x10, &x9);
  /* $conv2d_3: */
  conv2d_3_cnn_70_10_20_KT_7_convs((const array_float32_16_28_28 *) &x9, &x8);
  /* $max_pooling2d_1: */
  TMaxPool2D_keras_layers_C16_H26_W26_Ph2_Pw2_Sh2_Sw2_Tf32(
    (const array_float32_16_26_26 *) &x8,
    &x7);
  /* $conv2d_4: */
  conv2d_4_cnn_70_10_20_KT_7_convs((const array_float32_16_13_13 *) &x7, &x6);
  /* $conv2d_5: */
  conv2d_5_cnn_70_10_20_KT_7_convs((const array_float32_24_11_11 *) &x6, &x5);
  /* $conv2d_6: */
  conv2d_6_cnn_70_10_20_KT_7_convs((const array_float32_24_9_9 *) &x5, &x4);
  /* $max_pooling2d_2: */
  TMaxPool2D_keras_layers_C24_H7_W7_Ph2_Pw2_Sh2_Sw2_Tf32(
    (const array_float32_24_7_7 *) &x4,
    &x3);
  /* $flatten: */
  Flatten3D_keras_layers_N3_M3_L24_Tf32(
    (const array_float32_24_3_3 *) &x3,
    &x2);
  /* $dense: */
  dense_cnn_70_10_20_KT_7_convs((const array_float32_216 *) &x2, &x1);
  /* $dense_1: */
  dense_1_cnn_70_10_20_KT_7_convs(
    (const array_float32_32 *) &x1,
    keras_tensor_104);
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** cnn_70_10_20_KT_7_convs_cnn_70_10_20_KT_7_convs.c
*************************************************************$ */
