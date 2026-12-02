#include <unistd.h>
#include <stdlib.h>

int main(int ac, char **av)
{
    int i = 0;
    int j = 0;
    int printed = 0;
    char *temp = malloc(9999);
    if(ac > 1)
    {
        while(av[1][i] == ' ' || av[1][i] == '\t')
            i++;
        while(av[1][i] != ' ' && av[1][i] != '\t' && av[1][i])
            temp[j++] = av[1][i++];
        temp[j] = '\0';
        while(av[1][i])
        {
            while(av[1][i] == ' ' || av[1][i] == '\t')
                i++;
            if(printed && av[1][i])
                write(1," ",1);
            while(av[1][i] != ' ' && av[1][i] != '\t' && av[1][i])
            {
                write(1,&av[1][i++],1);
                printed = 1;
            }
        }
        if(j)
        {
            if(printed)
                write(1," ",1);
            write(1,temp,j);
        }
    }
    write(1,"\n",1);
}