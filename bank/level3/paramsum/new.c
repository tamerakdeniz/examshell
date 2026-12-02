#include <unistd.h>
void nbr(int n)
{
    if (n >= 10)
        nbr(n / 10);
    write(1,&"0123456789"[n % 10], 1);
    
}

int main(int ac, char **av)
{
    (void)av;
    nbr(ac-1);
    write(1,"\n",1);
}