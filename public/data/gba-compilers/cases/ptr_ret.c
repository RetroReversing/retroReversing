struct N { struct N *next; short key; };
struct N *ptr_ret(struct N *n, short key) { while (n) { if (n->key == key) return n; n = n->next; } return 0; }
