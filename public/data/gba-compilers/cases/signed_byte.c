int signed_byte(const signed char *p, int i) { signed char v = p[i]; return v < 0 ? -v : v; }
