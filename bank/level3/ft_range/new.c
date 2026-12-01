#include <stdlib.h>

int     *ft_range(int start, int end)
{
    int size = end - start;
    int *dizi = malloc(9999);
    int i = 0;
    int step = 1;
    if(size < 0)
    {
        size *= -1;
        step *= -1;
    }
    size++;
    while(i < size)
    {
        dizi[i] = start + i * step;
        i++;
    }
    return(dizi);
}