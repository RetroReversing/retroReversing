extern int helper(int);
int call_once(int x) { return helper(x) + 1; }
