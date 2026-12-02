#include <stdlib.h>
#include <stdio.h>

int main(int ac, char **av)
{
    int div = 1;
    int count = 0;
    int first = 0;
    int second = 0;

    if (ac == 3)
    {
        first = atoi(av[1]);
        second = atoi(av[2]);
        while (div <= second && div <= first)
        {
            if ((first % div == 0) && (second % div == 0))
                count = div;
            div++;
        }
        printf("%d", count);
    }
    printf("\n");
}