extern int helper(int);
struct S { unsigned short a, b; int c; unsigned char d; };
int void_ret(struct S *s, int n) { if (n > 3) { s->a = helper(n); } else { s->b += 2; } return s->a + (s->d << 2); }
