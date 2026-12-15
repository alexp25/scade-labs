/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "dense_1_resnet50_murmur_detection.h"
#include "dense_resnet50_murmur_detection.h"
#include "Flatten3D_keras_layers_N4_M4_L8_Tf32.h"
#include "TMaxPool2D_keras_layers_C8_H16_W16_Ph4_Pw4_Sh4_Sw4_Tf32.h"
#include "conv2d_resnet50_murmur_detection.h"
#include "conv2_block1_3_bn_resnet50_murmur_detection.h"
#include "conv2_block1_0_bn_resnet50_murmur_detection.h"
#include "conv2_block1_3_conv_resnet50_murmur_detection.h"
#include "conv2_block1_0_conv_resnet50_murmur_detection.h"
#include "conv2_block1_2_bn_resnet50_murmur_detection.h"
#include "conv2_block1_2_conv_resnet50_murmur_detection.h"
#include "conv2_block1_1_bn_resnet50_murmur_detection.h"
#include "conv2_block1_1_conv_resnet50_murmur_detection.h"
#include "TMaxPool2D_keras_layers_C64_H34_W34_Ph3_Pw3_Sh2_Sw2_Tf32.h"
#include "TZeroPadding2D_keras_layers_C64_H32_W32_Pht1_Phb1_Pwl1_Pwr1_Tf32.h"
#include "conv1_bn_resnet50_murmur_detection.h"
#include "conv1_conv_resnet50_murmur_detection.h"
#include "x4_TZeroPadding2D_keras_layers_C3_H64_W64_Pht3_Phb3_Pwl3_Pwr3_Tf32.h"
#include "resnet50_murmur_detection_resnet50_murmur_detection.h"

/* resnet50_murmur_detection::resnet50_murmur_detection */
void resnet50_murmur_detection_resnet50_murmur_detection(
  /* input_layer */
  const array_float32_3_64_64 *input_layer,
  /* keras_tensor_46 */array_float32_1 * restrict keras_tensor_46)
{
  swan_size x1;
  swan_size x2;
  swan_size x3;
  array_float32_256_16_16 x4;
  array_float32_64_16_16 x5;
  array_float32_64_16_16 x6;
  array_float32_64_16_16 x7;
  array_float32_64_16_16 x8;
  array_float32_64_16_16 x9;
  array_float32_64_32_32 x10;
  array_float32_64_32_32 x11;
  array_float32_256_16_16 x12;
  array_float32_256_16_16 x13;
  array_float32_64_32_32 x14;
  array_float32_3_70_70 x15;
  array_float32_64_34_34 x16;
  array_float32_64_16_16 x17;
  array_float32_64_16_16 x18;
  array_float32_256_16_16 x19;
  array_float32_256_16_16 x20;
  array_float32_32 x21;
  array_float32_128 x22;
  array_float32_8_4_4 x23;
  array_float32_8_16_16 x24;

  /* $conv1_pad: */
  x4_TZeroPadding2D_keras_layers_C3_H64_W64_Pht3_Phb3_Pwl3_Pwr3_Tf32(
    input_layer,
    &x15);
  /* $conv1_conv: */
  conv1_conv_resnet50_murmur_detection(
    (const array_float32_3_70_70 *) &x15,
    &x14);
  /* $conv1_bn: */
  conv1_bn_resnet50_murmur_detection(
    (const array_float32_64_32_32 *) &x14,
    &x11);
  for (x1 = 0; x1 < 32; x1++) {
    for (x2 = 0; x2 < 32; x2++) {
      for (x3 = 0; x3 < 64; x3++) {
        if (x11[x1][x2][x3] >= swan_lit_float32(0)) {
          x10[x1][x2][x3] = x11[x1][x2][x3];
        }
        else {
          x10[x1][x2][x3] = swan_lit_float32(0);
        }
      }
    }
  }
  /* $pool1_pad: */
  TZeroPadding2D_keras_layers_C64_H32_W32_Pht1_Phb1_Pwl1_Pwr1_Tf32(
    (const array_float32_64_32_32 *) &x10,
    &x16);
  /* $pool1_pool: */
  TMaxPool2D_keras_layers_C64_H34_W34_Ph3_Pw3_Sh2_Sw2_Tf32(
    (const array_float32_64_34_34 *) &x16,
    &x6);
  /* $conv2_block1_0_conv: */
  conv2_block1_0_conv_resnet50_murmur_detection(
    (const array_float32_64_16_16 *) &x6,
    &x19);
  /* $conv2_block1_0_bn: */
  conv2_block1_0_bn_resnet50_murmur_detection(
    (const array_float32_256_16_16 *) &x19,
    &x12);
  /* $conv2_block1_1_conv: */
  conv2_block1_1_conv_resnet50_murmur_detection(
    (const array_float32_64_16_16 *) &x6,
    &x17);
  /* $conv2_block1_1_bn: */
  conv2_block1_1_bn_resnet50_murmur_detection(
    (const array_float32_64_16_16 *) &x17,
    &x9);
  for (x1 = 0; x1 < 16; x1++) {
    for (x2 = 0; x2 < 16; x2++) {
      for (x3 = 0; x3 < 64; x3++) {
        if (x9[x1][x2][x3] >= swan_lit_float32(0)) {
          x8[x1][x2][x3] = x9[x1][x2][x3];
        }
        else {
          x8[x1][x2][x3] = swan_lit_float32(0);
        }
      }
    }
  }
  /* $conv2_block1_2_conv: */
  conv2_block1_2_conv_resnet50_murmur_detection(
    (const array_float32_64_16_16 *) &x8,
    &x18);
  /* $conv2_block1_2_bn: */
  conv2_block1_2_bn_resnet50_murmur_detection(
    (const array_float32_64_16_16 *) &x18,
    &x7);
  for (x1 = 0; x1 < 16; x1++) {
    for (x2 = 0; x2 < 16; x2++) {
      for (x3 = 0; x3 < 64; x3++) {
        if (x7[x1][x2][x3] >= swan_lit_float32(0)) {
          x5[x1][x2][x3] = x7[x1][x2][x3];
        }
        else {
          x5[x1][x2][x3] = swan_lit_float32(0);
        }
      }
    }
  }
  /* $conv2_block1_3_conv: */
  conv2_block1_3_conv_resnet50_murmur_detection(
    (const array_float32_64_16_16 *) &x5,
    &x20);
  /* $conv2_block1_3_bn: */
  conv2_block1_3_bn_resnet50_murmur_detection(
    (const array_float32_256_16_16 *) &x20,
    &x13);
  for (x1 = 0; x1 < 16; x1++) {
    for (x2 = 0; x2 < 16; x2++) {
      for (x3 = 0; x3 < 256; x3++) {
        x4[x1][x2][x3] = x12[x1][x2][x3] + x13[x1][x2][x3];
        if (!(x4[x1][x2][x3] >= swan_lit_float32(0))) {
          x4[x1][x2][x3] = swan_lit_float32(0);
        }
      }
    }
  }
  /* $conv2d: */
  conv2d_resnet50_murmur_detection((const array_float32_256_16_16 *) &x4, &x24);
  /* $max_pooling2d: */
  TMaxPool2D_keras_layers_C8_H16_W16_Ph4_Pw4_Sh4_Sw4_Tf32(
    (const array_float32_8_16_16 *) &x24,
    &x23);
  /* $flatten: */
  Flatten3D_keras_layers_N4_M4_L8_Tf32(
    (const array_float32_8_4_4 *) &x23,
    &x22);
  /* $dense: */
  dense_resnet50_murmur_detection((const array_float32_128 *) &x22, &x21);
  /* $dense_1: */
  dense_1_resnet50_murmur_detection(
    (const array_float32_32 *) &x21,
    keras_tensor_46);
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** resnet50_murmur_detection_resnet50_murmur_detection.c
*************************************************************$ */
