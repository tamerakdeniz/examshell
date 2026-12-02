unsigned char	reverse_bits(unsigned char octet)
{
    int bit = 8;
    unsigned char res = 0;
    while(bit--)
    {
        res = (res << 1) | (octet & 1);
        octet >>= 1;
    }
    return(res);
}