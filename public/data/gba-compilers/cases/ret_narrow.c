extern int helper(int);
extern unsigned char flag;
unsigned char ret_narrow(int x) { if (flag) return 0; flag = helper(x); return flag; }
