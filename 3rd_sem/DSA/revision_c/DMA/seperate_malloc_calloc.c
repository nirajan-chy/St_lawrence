#include <stdio.h>
#include <stdlib.h>

int main() {
    int n = 5;

    // Using malloc
    int *p = malloc(n * sizeof(int));

    // Using calloc
    int *q = calloc(n, sizeof(int));

    printf("malloc address: %p\n", (void*)p);
    printf("calloc address: %p\n", (void*)q);

    // Initialize both ourselves
    for (int i = 0; i < n; i++) {
        p[i] = i + 1;
        q[i] = i + 1;
    }

    free(p);
    free(q);

    return 0;
}