using System;
using System.IO;

public static class GameExheader {
    static byte[] Read(Stream s, int n) {
        byte[] b=new byte[n]; int p=0;
        while(p<n) { int got=s.Read(b,p,n-p); if(got==0)throw new InvalidDataException("Truncated game header"); p+=got; }
        return b;
    }
    public static byte[] Extract(string path) {
        using(var s=new FileStream(path,FileMode.Open,FileAccess.Read,FileShare.Read)) {
            byte[] h=Read(s,512); long offset=0;
            if(System.Text.Encoding.ASCII.GetString(h,256,4)=="NCSD") {
                offset=(long)BitConverter.ToUInt32(h,0x120)*512;
                if(offset<512)throw new InvalidDataException("Invalid main partition offset");
                s.Position=offset; h=Read(s,512);
            }
            if(System.Text.Encoding.ASCII.GetString(h,256,4)!="NCCH" || BitConverter.ToUInt64(h,0x118)!=0x0004000000199200UL || BitConverter.ToUInt32(h,0x180)!=0x400)
                throw new InvalidDataException("Unsupported game extended header");
            s.Position=offset+512; return Read(s,0x400);
        }
    }
    public static byte[] Merge(byte[] original, byte[] replacement) {
        if((original.Length!=0x400 && original.Length!=0x800) || replacement.Length!=0x400)
            throw new InvalidDataException("Invalid extended header length");
        for(int i=0;i<0x400;i++)if((i<0x18 || i>=0x1c) && original[i]!=replacement[i])
            throw new InvalidDataException("Extended header does not match source game");
        if(BitConverter.ToUInt32(original,0x18)!=0x62403c || BitConverter.ToUInt32(replacement,0x18)!=0x625000)
            throw new InvalidDataException("Unexpected code reservation");
        byte[] result=(byte[])original.Clone(); Buffer.BlockCopy(replacement,0,result,0,0x400); return result;
    }
}
