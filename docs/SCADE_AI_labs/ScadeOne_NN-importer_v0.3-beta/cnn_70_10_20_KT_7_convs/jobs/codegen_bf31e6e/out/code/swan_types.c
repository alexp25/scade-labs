/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_types.h"

#ifdef swan_use_array_float32_24_9
swan_bool swan_eq_array_float32_24_9(
  const array_float32_24_9 *swan_c1,
  const array_float32_24_9 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 9; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_24(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_24_9 */

#ifdef swan_use_array_float32_3_3_24_24
swan_bool swan_eq_array_float32_3_3_24_24(
  const array_float32_3_3_24_24 *swan_c1,
  const array_float32_3_3_24_24 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 24; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_3_3_24(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_3_3_24_24 */

#ifdef swan_use_array_float32_8
swan_bool swan_eq_array_float32_8(
  const array_float32_8 *swan_c1,
  const array_float32_8 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 8; swan_ci++) {
    swan_equ = swan_equ && (*swan_c1)[swan_ci] == (*swan_c2)[swan_ci];
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_8 */

#ifdef swan_use_array_float32_2
swan_bool swan_eq_array_float32_2(
  const array_float32_2 *swan_c1,
  const array_float32_2 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 2; swan_ci++) {
    swan_equ = swan_equ && (*swan_c1)[swan_ci] == (*swan_c2)[swan_ci];
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_2 */

#ifdef swan_use_array_float32_8_62
swan_bool swan_eq_array_float32_8_62(
  const array_float32_8_62 *swan_c1,
  const array_float32_8_62 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 62; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_8(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_8_62 */

#ifdef swan_use_array_float32_16_28
swan_bool swan_eq_array_float32_16_28(
  const array_float32_16_28 *swan_c1,
  const array_float32_16_28 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 28; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_16(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_16_28 */

#ifdef swan_use_array_float32_3_3_1_8
swan_bool swan_eq_array_float32_3_3_1_8(
  const array_float32_3_3_1_8 *swan_c1,
  const array_float32_3_3_1_8 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 8; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_3_3_1(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_3_3_1_8 */

#ifdef swan_use_array_float32_3_3_8_16
swan_bool swan_eq_array_float32_3_3_8_16(
  const array_float32_3_3_8_16 *swan_c1,
  const array_float32_3_3_8_16 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 16; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_3_3_8(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_3_3_8_16 */

#ifdef swan_use_array_float32_32
swan_bool swan_eq_array_float32_32(
  const array_float32_32 *swan_c1,
  const array_float32_32 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 32; swan_ci++) {
    swan_equ = swan_equ && (*swan_c1)[swan_ci] == (*swan_c2)[swan_ci];
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_32 */

#ifdef swan_use_array_float32_32_216
swan_bool swan_eq_array_float32_32_216(
  const array_float32_32_216 *swan_c1,
  const array_float32_32_216 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 216; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_32(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_32_216 */

#ifdef swan_use_array_float32_1
swan_bool swan_eq_array_float32_1(
  const array_float32_1 *swan_c1,
  const array_float32_1 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 1; swan_ci++) {
    swan_equ = swan_equ && (*swan_c1)[swan_ci] == (*swan_c2)[swan_ci];
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_1 */

#ifdef swan_use_array_float32_8_62_62
swan_bool swan_eq_array_float32_8_62_62(
  const array_float32_8_62_62 *swan_c1,
  const array_float32_8_62_62 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 62; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_8_62(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_8_62_62 */

#ifdef swan_use_array_float32_216
swan_bool swan_eq_array_float32_216(
  const array_float32_216 *swan_c1,
  const array_float32_216 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 216; swan_ci++) {
    swan_equ = swan_equ && (*swan_c1)[swan_ci] == (*swan_c2)[swan_ci];
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_216 */

#ifdef swan_use_array_float32_24_3_3
swan_bool swan_eq_array_float32_24_3_3(
  const array_float32_24_3_3 *swan_c1,
  const array_float32_24_3_3 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 3; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_24_3(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_24_3_3 */

#ifdef swan_use_array_float32_16
swan_bool swan_eq_array_float32_16(
  const array_float32_16 *swan_c1,
  const array_float32_16 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 16; swan_ci++) {
    swan_equ = swan_equ && (*swan_c1)[swan_ci] == (*swan_c2)[swan_ci];
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_16 */

#ifdef swan_use_array_float32_24_3
swan_bool swan_eq_array_float32_24_3(
  const array_float32_24_3 *swan_c1,
  const array_float32_24_3 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 3; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_24(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_24_3 */

#ifdef swan_use_array_float32_1_64
swan_bool swan_eq_array_float32_1_64(
  const array_float32_1_64 *swan_c1,
  const array_float32_1_64 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 64; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_1(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_1_64 */

#ifdef swan_use_array_float32_16_26_26
swan_bool swan_eq_array_float32_16_26_26(
  const array_float32_16_26_26 *swan_c1,
  const array_float32_16_26_26 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 26; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_16_26(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_16_26_26 */

#ifdef swan_use_array_float32_3
swan_bool swan_eq_array_float32_3(
  const array_float32_3 *swan_c1,
  const array_float32_3 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 3; swan_ci++) {
    swan_equ = swan_equ && (*swan_c1)[swan_ci] == (*swan_c2)[swan_ci];
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_3 */

#ifdef swan_use_array_float32_3_3_16_24
swan_bool swan_eq_array_float32_3_3_16_24(
  const array_float32_3_3_16_24 *swan_c1,
  const array_float32_3_3_16_24 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 24; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_3_3_16(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_3_3_16_24 */

#ifdef swan_use_array_float32_24_11_11
swan_bool swan_eq_array_float32_24_11_11(
  const array_float32_24_11_11 *swan_c1,
  const array_float32_24_11_11 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 11; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_24_11(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_24_11_11 */

#ifdef swan_use_array_float32_8_30_30
swan_bool swan_eq_array_float32_8_30_30(
  const array_float32_8_30_30 *swan_c1,
  const array_float32_8_30_30 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 30; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_8_30(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_8_30_30 */

#ifdef swan_use_array_float32_24_11
swan_bool swan_eq_array_float32_24_11(
  const array_float32_24_11 *swan_c1,
  const array_float32_24_11 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 11; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_24(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_24_11 */

#ifdef swan_use_array_float32_3_3
swan_bool swan_eq_array_float32_3_3(
  const array_float32_3_3 *swan_c1,
  const array_float32_3_3 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 3; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_3(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_3_3 */

#ifdef swan_use_array_float32_16_28_28
swan_bool swan_eq_array_float32_16_28_28(
  const array_float32_16_28_28 *swan_c1,
  const array_float32_16_28_28 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 28; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_16_28(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_16_28_28 */

#ifdef swan_use_array_float32_3_3_16
swan_bool swan_eq_array_float32_3_3_16(
  const array_float32_3_3_16 *swan_c1,
  const array_float32_3_3_16 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 16; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_3_3(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_3_3_16 */

#ifdef swan_use_array_float32_8_60_60
swan_bool swan_eq_array_float32_8_60_60(
  const array_float32_8_60_60 *swan_c1,
  const array_float32_8_60_60 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 60; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_8_60(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_8_60_60 */

#ifdef swan_use_array_float32_24
swan_bool swan_eq_array_float32_24(
  const array_float32_24 *swan_c1,
  const array_float32_24 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 24; swan_ci++) {
    swan_equ = swan_equ && (*swan_c1)[swan_ci] == (*swan_c2)[swan_ci];
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_24 */

#ifdef swan_use_array_float32_24_7
swan_bool swan_eq_array_float32_24_7(
  const array_float32_24_7 *swan_c1,
  const array_float32_24_7 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 7; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_24(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_24_7 */

#ifdef swan_use_array_float32_8_30
swan_bool swan_eq_array_float32_8_30(
  const array_float32_8_30 *swan_c1,
  const array_float32_8_30 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 30; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_8(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_8_30 */

#ifdef swan_use_array_float32_16_26
swan_bool swan_eq_array_float32_16_26(
  const array_float32_16_26 *swan_c1,
  const array_float32_16_26 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 26; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_16(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_16_26 */

#ifdef swan_use_array_float32_1_64_64
swan_bool swan_eq_array_float32_1_64_64(
  const array_float32_1_64_64 *swan_c1,
  const array_float32_1_64_64 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 64; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_1_64(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_1_64_64 */

#ifdef swan_use_array_float32_3_3_8
swan_bool swan_eq_array_float32_3_3_8(
  const array_float32_3_3_8 *swan_c1,
  const array_float32_3_3_8 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 8; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_3_3(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_3_3_8 */

#ifdef swan_use_array_float32_16_13_13
swan_bool swan_eq_array_float32_16_13_13(
  const array_float32_16_13_13 *swan_c1,
  const array_float32_16_13_13 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 13; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_16_13(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_16_13_13 */

#ifdef swan_use_array_float32_8_60
swan_bool swan_eq_array_float32_8_60(
  const array_float32_8_60 *swan_c1,
  const array_float32_8_60 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 60; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_8(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_8_60 */

#ifdef swan_use_array_float32_3_3_24
swan_bool swan_eq_array_float32_3_3_24(
  const array_float32_3_3_24 *swan_c1,
  const array_float32_3_3_24 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 24; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_3_3(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_3_3_24 */

#ifdef swan_use_array_float32_3_3_8_8
swan_bool swan_eq_array_float32_3_3_8_8(
  const array_float32_3_3_8_8 *swan_c1,
  const array_float32_3_3_8_8 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 8; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_3_3_8(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_3_3_8_8 */

#ifdef swan_use_array_float32_3_3_16_16
swan_bool swan_eq_array_float32_3_3_16_16(
  const array_float32_3_3_16_16 *swan_c1,
  const array_float32_3_3_16_16 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 16; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_3_3_16(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_3_3_16_16 */

#ifdef swan_use_array_float32_24_9_9
swan_bool swan_eq_array_float32_24_9_9(
  const array_float32_24_9_9 *swan_c1,
  const array_float32_24_9_9 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 9; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_24_9(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_24_9_9 */

#ifdef swan_use_array_float32_1_32
swan_bool swan_eq_array_float32_1_32(
  const array_float32_1_32 *swan_c1,
  const array_float32_1_32 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 32; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_1(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_1_32 */

#ifdef swan_use_array_float32_24_7_7
swan_bool swan_eq_array_float32_24_7_7(
  const array_float32_24_7_7 *swan_c1,
  const array_float32_24_7_7 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 7; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_24_7(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_24_7_7 */

#ifdef swan_use_array_float32_3_3_1
swan_bool swan_eq_array_float32_3_3_1(
  const array_float32_3_3_1 *swan_c1,
  const array_float32_3_3_1 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 1; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_3_3(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_3_3_1 */

#ifdef swan_use_array_float32_16_13
swan_bool swan_eq_array_float32_16_13(
  const array_float32_16_13 *swan_c1,
  const array_float32_16_13 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 13; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_16(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_16_13 */

/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** swan_types.c
*************************************************************$ */
