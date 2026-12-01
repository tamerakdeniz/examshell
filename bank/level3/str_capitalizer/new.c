#include <unistd.h>

int main(int ac, char **av)
{
    int i = 0;
    int a = 0;
    int c = ac-1;
    if(ac > 1)
    {
        while(c--)
        {
            a += 1;
            i = 0;
            while(av[a][i])
            {
                if (av[a][i] >= 'A' && av[a][i] <= 'Z')
                    av[a][i] += 32;
                if (av[a][i] >= 'a' && av[a][i] <= 'z' && (i == 0 || av[a][i-1] == ' ' || av[a][i-1] == '\t'))
                    av[a][i] -= 32;
                write(1, &av[a][i++], 1);
            }
            write(1, "\n", 1);
        }
    }
    if (ac <= 1)
        write(1,"\n",1);
}