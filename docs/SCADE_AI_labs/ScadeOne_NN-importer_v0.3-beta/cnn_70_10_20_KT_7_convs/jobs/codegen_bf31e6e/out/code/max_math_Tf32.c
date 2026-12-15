/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** Command: swan_cg.exe config.json -student
*************************************************************$ */
#include "swan_sensors.h"
#include "swan_consts.h"
#include "max_math_Tf32.h"

/* math::max */
swan_float32 max_math_Tf32(/* x1 */swan_float32 x1, /* x2 */swan_float32 x2)
{
  /* y */
  swan_float32 y;

  if (x1 >= x2) {
    y = x1;
  }
  else {
    y = x2;
  }
  return y;
}



/* $ Ansys Scade One - Swan Code Generator - Version 2.4.0 - Build 0955 
** max_math_Tf32.c
*************************************************************$ */
