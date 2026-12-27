package org.psalmprax.bibleinmotion;

import java.nio.file.*;
import java.util.*;

final class NativeBibleTest {
    static int checks=0;
    static void check(boolean b,String message){checks++;if(!b)throw new AssertionError(message);}
    public static void main(String[] args)throws Exception{
        Path root=Paths.get(args[0]);
        NativeBible bible=new NativeBible(p->Files.newInputStream(root.resolve(p)));
        check(bible.books.size()==66,"book count");
        int chapters=0,verses=0;
        NativeBible.Book last=null;int lastC=0;
        for(NativeBible.Book b:bible.books){
            check(b.chapters>0&&b.name.length()>0,"book metadata");
            for(int c=1;c<=b.chapters;c++){chapters++;List<String> v=bible.chapter(b,c);check(!v.isEmpty(),"chapter nonempty "+b.id+c);
                for(String s:v){check(s!=null&&!s.isEmpty(),"verse nonempty");verses++;}
                if(last!=null){NativeBible.Passage next=bible.adjacent(last,lastC,1),prev=bible.adjacent(b,c,-1);
                    check(next!=null&&next.book==b&&next.chapter==c,"forward cursor");check(prev!=null&&prev.book==last&&prev.chapter==lastC,"reverse cursor");
                }
                check(NativeBible.clampVerse(9999,v.size())==v.size(),"resume upper bound");
                check(NativeBible.clampVerse(-3,v.size())==1,"resume lower bound");
                last=b;lastC=c;
            }
        }
        check(chapters==1189,"chapters");check(verses==31102,"KJV verse count");
        check(bible.adjacent(bible.books.get(0),1,-1)==null,"no chapter before Genesis");
        check(bible.adjacent(last,lastC,1)==null,"no chapter after Revelation");
        List<String> creation=bible.chapter(bible.book("gen"),1);
        check(creation.size()==31,"Genesis 1 verse count");
        check(creation.get(8).contains("waters")&&creation.get(8).contains("dry land"),"featured verse reference");
        check(bible.book("psa").chapters==150,"Psalms");
        System.out.println("PASS "+checks+" checks: "+bible.books.size()+" books / "+chapters+" chapters / "+verses+" exact stored verses; all chapter transitions and resume bounds");
    }
}
