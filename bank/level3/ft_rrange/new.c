#include <stdlib.h>
int     *ft_rrange(int start, int end)
{
    int i = 0;
    int step = -1;
    int size = end - start;
    int *dizi = malloc(9999);
    if(size < 0)
    {
        step *= -1;
        size *= -1;
    }
    size++;
    while(i < size)
    {
        dizi[i] = end + i * step;
        i++;
    }
    return(dizi);
}