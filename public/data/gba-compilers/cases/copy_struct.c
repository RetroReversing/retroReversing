struct V { int x, y, z; }; extern void use(struct V *);
void copy_struct(struct V *d, struct V *s) { struct V t; t = *s; t.y += 4; *d = t; use(d); }
