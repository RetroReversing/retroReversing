extern int helper(int);
int four_live(int a, int b, int c) { int x = helper(a); int y = helper(b); return x + y + c; }
