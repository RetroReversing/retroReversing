extern int helper(int);
int no_return_value(int x) { if (x) return helper(x); }
