/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "half_math_Tui32.h"

/* math::half */
swan_uint32 half_math_Tui32(/* x */swan_uint32 x)
{
  swan_uint32 x1;
  /* y */
  swan_uint32 y;

  if (x % swan_lit_uint32(2) == swan_lit_uint32(0)) {
    x1 = swan_lit_uint32(0);
  }
  else {
    x1 = swan_lit_uint32(1);
  }
  y = x / swan_lit_uint32(2) + x1;
  return y;
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** half_math_Tui32.c
*************************************************************$ */
