/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_types.h"

#ifdef swan_use_array_float32_3_70
swan_bool swan_eq_array_float32_3_70(
  const array_float32_3_70 *swan_c1,
  const array_float32_3_70 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 70; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_3(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_3_70 */

#ifdef swan_use_array_float32_3_3_64
swan_bool swan_eq_array_float32_3_3_64(
  const array_float32_3_3_64 *swan_c1,
  const array_float32_3_3_64 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 64; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_3_3(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_3_3_64 */

#ifdef swan_use_array_float32_4
swan_bool swan_eq_array_float32_4(
  const array_float32_4 *swan_c1,
  const array_float32_4 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 4; swan_ci++) {
    swan_equ = swan_equ && (*swan_c1)[swan_ci] == (*swan_c2)[swan_ci];
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_4 */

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

#ifdef swan_use_array_float32_3_64_64
swan_bool swan_eq_array_float32_3_64_64(
  const array_float32_3_64_64 *swan_c1,
  const array_float32_3_64_64 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 64; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_3_64(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_3_64_64 */

#ifdef swan_use_array_float32_1_1_256
swan_bool swan_eq_array_float32_1_1_256(
  const array_float32_1_1_256 *swan_c1,
  const array_float32_1_1_256 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 256; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_1_1(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_1_1_256 */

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

#ifdef swan_use_array_float32_1_1_64_256
swan_bool swan_eq_array_float32_1_1_64_256(
  const array_float32_1_1_64_256 *swan_c1,
  const array_float32_1_1_64_256 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 256; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_1_1_64(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_1_1_64_256 */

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

#ifdef swan_use_array_float32_8_16_16
swan_bool swan_eq_array_float32_8_16_16(
  const array_float32_8_16_16 *swan_c1,
  const array_float32_8_16_16 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 16; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_8_16(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_8_16_16 */

#ifdef swan_use_array_float32_8_4_4
swan_bool swan_eq_array_float32_8_4_4(
  const array_float32_8_4_4 *swan_c1,
  const array_float32_8_4_4 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 4; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_8_4(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_8_4_4 */

#ifdef swan_use_array_float32_32_128
swan_bool swan_eq_array_float32_32_128(
  const array_float32_32_128 *swan_c1,
  const array_float32_32_128 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 128; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_32(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_32_128 */

#ifdef swan_use_array_float32_64_34
swan_bool swan_eq_array_float32_64_34(
  const array_float32_64_34 *swan_c1,
  const array_float32_64_34 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 34; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_64(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_64_34 */

#ifdef swan_use_array_float32_1_1_64
swan_bool swan_eq_array_float32_1_1_64(
  const array_float32_1_1_64 *swan_c1,
  const array_float32_1_1_64 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 64; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_1_1(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_1_1_64 */

#ifdef swan_use_array_float32_256
swan_bool swan_eq_array_float32_256(
  const array_float32_256 *swan_c1,
  const array_float32_256 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 256; swan_ci++) {
    swan_equ = swan_equ && (*swan_c1)[swan_ci] == (*swan_c2)[swan_ci];
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_256 */

#ifdef swan_use_array_float32_8_16
swan_bool swan_eq_array_float32_8_16(
  const array_float32_8_16 *swan_c1,
  const array_float32_8_16 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 16; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_8(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_8_16 */

#ifdef swan_use_array_float32_7
swan_bool swan_eq_array_float32_7(
  const array_float32_7 *swan_c1,
  const array_float32_7 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 7; swan_ci++) {
    swan_equ = swan_equ && (*swan_c1)[swan_ci] == (*swan_c2)[swan_ci];
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_7 */

#ifdef swan_use_array_float32_64_16_16
swan_bool swan_eq_array_float32_64_16_16(
  const array_float32_64_16_16 *swan_c1,
  const array_float32_64_16_16 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 16; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_64_16(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_64_16_16 */

#ifdef swan_use_array_float32_64
swan_bool swan_eq_array_float32_64(
  const array_float32_64 *swan_c1,
  const array_float32_64 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 64; swan_ci++) {
    swan_equ = swan_equ && (*swan_c1)[swan_ci] == (*swan_c2)[swan_ci];
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_64 */

#ifdef swan_use_array_float32_7_7
swan_bool swan_eq_array_float32_7_7(
  const array_float32_7_7 *swan_c1,
  const array_float32_7_7 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 7; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_7(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_7_7 */

#ifdef swan_use_array_float32_7_7_3_64
swan_bool swan_eq_array_float32_7_7_3_64(
  const array_float32_7_7_3_64 *swan_c1,
  const array_float32_7_7_3_64 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 64; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_7_7_3(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_7_7_3_64 */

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

#ifdef swan_use_array_float32_18
swan_bool swan_eq_array_float32_18(
  const array_float32_18 *swan_c1,
  const array_float32_18 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 18; swan_ci++) {
    swan_equ = swan_equ && (*swan_c1)[swan_ci] == (*swan_c2)[swan_ci];
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_18 */

#ifdef swan_use_array_float32_18_18
swan_bool swan_eq_array_float32_18_18(
  const array_float32_18_18 *swan_c1,
  const array_float32_18_18 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 18; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_18(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_18_18 */

#ifdef swan_use_array_float32_64_34_34
swan_bool swan_eq_array_float32_64_34_34(
  const array_float32_64_34_34 *swan_c1,
  const array_float32_64_34_34 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 34; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_64_34(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_64_34_34 */

#ifdef swan_use_array_float32_64_32_32
swan_bool swan_eq_array_float32_64_32_32(
  const array_float32_64_32_32 *swan_c1,
  const array_float32_64_32_32 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 32; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_64_32(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_64_32_32 */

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

#ifdef swan_use_array_float32_256_16_16
swan_bool swan_eq_array_float32_256_16_16(
  const array_float32_256_16_16 *swan_c1,
  const array_float32_256_16_16 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 16; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_256_16(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_256_16_16 */

#ifdef swan_use_array_float32_128
swan_bool swan_eq_array_float32_128(
  const array_float32_128 *swan_c1,
  const array_float32_128 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 128; swan_ci++) {
    swan_equ = swan_equ && (*swan_c1)[swan_ci] == (*swan_c2)[swan_ci];
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_128 */

#ifdef swan_use_array_float32_1_1_64_64
swan_bool swan_eq_array_float32_1_1_64_64(
  const array_float32_1_1_64_64 *swan_c1,
  const array_float32_1_1_64_64 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 64; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_1_1_64(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_1_1_64_64 */

#ifdef swan_use_array_float32_64_32
swan_bool swan_eq_array_float32_64_32(
  const array_float32_64_32 *swan_c1,
  const array_float32_64_32 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 32; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_64(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_64_32 */

#ifdef swan_use_array_float32_18_18_64
swan_bool swan_eq_array_float32_18_18_64(
  const array_float32_18_18_64 *swan_c1,
  const array_float32_18_18_64 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 64; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_18_18(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_18_18_64 */

#ifdef swan_use_array_float32_64_16
swan_bool swan_eq_array_float32_64_16(
  const array_float32_64_16 *swan_c1,
  const array_float32_64_16 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 16; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_64(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_64_16 */

#ifdef swan_use_array_float32_3_3_64_64
swan_bool swan_eq_array_float32_3_3_64_64(
  const array_float32_3_3_64_64 *swan_c1,
  const array_float32_3_3_64_64 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 64; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_3_3_64(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_3_3_64_64 */

#ifdef swan_use_array_float32_8_4
swan_bool swan_eq_array_float32_8_4(
  const array_float32_8_4 *swan_c1,
  const array_float32_8_4 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 4; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_8(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_8_4 */

#ifdef swan_use_array_float32_3_70_70
swan_bool swan_eq_array_float32_3_70_70(
  const array_float32_3_70_70 *swan_c1,
  const array_float32_3_70_70 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 70; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_3_70(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_3_70_70 */

#ifdef swan_use_array_float32_256_16
swan_bool swan_eq_array_float32_256_16(
  const array_float32_256_16 *swan_c1,
  const array_float32_256_16 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 16; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_256(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_256_16 */

#ifdef swan_use_array_float32_1_1
swan_bool swan_eq_array_float32_1_1(
  const array_float32_1_1 *swan_c1,
  const array_float32_1_1 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 1; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_1(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_1_1 */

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

#ifdef swan_use_array_float32_3_64
swan_bool swan_eq_array_float32_3_64(
  const array_float32_3_64 *swan_c1,
  const array_float32_3_64 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 64; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_3(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_3_64 */

#ifdef swan_use_array_float32_1_1_256_8
swan_bool swan_eq_array_float32_1_1_256_8(
  const array_float32_1_1_256_8 *swan_c1,
  const array_float32_1_1_256_8 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 8; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_1_1_256(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_1_1_256_8 */

#ifdef swan_use_array_float32_7_7_3
swan_bool swan_eq_array_float32_7_7_3(
  const array_float32_7_7_3 *swan_c1,
  const array_float32_7_7_3 *swan_c2)
{
  swan_bool swan_equ;
  swan_size swan_ci;

  swan_equ = swan_true;
  for (swan_ci = 0; swan_ci < 3; swan_ci++) {
    swan_equ = swan_equ && swan_eq_array_float32_7_7(
        &(*swan_c1)[swan_ci],
        &(*swan_c2)[swan_ci]);
  }
  return swan_equ;
}
#endif /* swan_use_array_float32_7_7_3 */

/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** swan_types.c
*************************************************************$ */
