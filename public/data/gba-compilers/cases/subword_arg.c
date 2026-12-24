extern void out(unsigned char, short);
void subword_arg(int a, int b) { out(a, b); out(b >> 8, a >> 4); }
