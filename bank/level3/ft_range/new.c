#include <stdlib.h>
int     *ft_range(int start, int end)
{
    int size = end - start;
    int i = 0;
    int direction = 1;
    int *dizi = malloc(9999);
    if(size < 0)
    {
        direction *= -1;
        size *= -1;
    }
    size++;
    while(i < size)
    {
        dizi[i] = start + i * direction;
        i++;
    }
    return(dizi);
}