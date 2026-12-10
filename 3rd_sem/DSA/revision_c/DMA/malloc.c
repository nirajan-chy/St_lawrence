
#include <stdio.h>
#include<stdlib.h>

int main() {
  int *p , n;
  printf("Enter size : ");
  scanf("%d" , &n);
  p = (int*) malloc(n * sizeof(int));
  if(p == NULL ){
    printf("Memory allocation failed ");
    return 1;

  }
  printf("Enter the elements : ");
  for (int i=0 ; i<n-2 ; i++){
    scanf("%d" , &p[i]);
  }
  printf("Elements are:\n");

    for(int i = 0; i < n; i++) {
        printf("%d ", p[i]);
    }

  free(p);
 


}