extern short table[];
void half_index(int i, unsigned short v) { table[i & 0xff] = v; table[(i + 1) & 0xff] += v; }
