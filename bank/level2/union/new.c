#include <unistd.h>

int main(int ac, char **av)
{
    int i = 1;
    int j = 0;
    int seen[256] = {0};
    if(ac == 3)
    {
        while(i <= 2)
        {
            j = 0;
            while(av[i][j])
            {
                if (seen[(unsigned char)av[i][j]] == 0)
                {
                    write(1, &av[i][j], 1);
                    seen[(unsigned char)av[i][j]] = 1;
                }
                j++;
            }
            i++;
        }
    }
    write(1,"\n",1);
}