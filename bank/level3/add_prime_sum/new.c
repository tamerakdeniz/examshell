#include <unistd.h>
void nbr(int nb)
{
    if(nb >= 10)
        nbr(nb/10);
    write(1,&"0123456789"[nb%10],1);
}

int main(int ac, char **av)
{
    int i = 0;
    int nb = 0;
    int sum = 0;
    int div = 0;
    int check = 2;
    if(ac == 2)
    {
        while(av[1][i] >= '0' && av[1][i] <= '9')
            nb = nb * 10 + av[1][i++] - '0';
        while(check <= nb)
        {
            div = 2;
            while(div * div <= check && check % div)
                div++;
            if(div * div > check)
                sum += check;
            check++;
        }
    }
    nbr(sum);
    write(1,"\n",1);
}