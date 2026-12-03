#include <stdlib.h>

char *ft_itoa(int nbr)
{
    long n = nbr;
    int copy = nbr;
    int len = 1;
    char *str;

    if (nbr < 0)
    {
        len++;
        n = -n;
    }
    while (copy /= 10)
        len++;
    str = malloc(len + 1);
    if (!str)
        return (NULL);
    str[len] = '\0';
    while (len--)
    {
        str[len] = n % 10 + '0';
        n /= 10;
    }
    if (nbr < 0)
        str[0] = '-';
    return (str);
}
