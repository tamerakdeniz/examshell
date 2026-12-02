#include <unistd.h>
void	print_bits(unsigned char octet)
{
    int bit = 8;
    int i = 0;
    while(bit--)
    {
        i = ((octet >> bit) & 1) + '0';
        write(1,&i,1);
    }
}