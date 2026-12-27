package org.psalmprax.bibleinmotion;

import android.content.ContentProvider;
import android.content.ContentValues;
import android.database.Cursor;
import android.database.MatrixCursor;
import android.net.Uri;
import android.os.ParcelFileDescriptor;
import android.provider.OpenableColumns;
import java.io.File;
import java.io.FileNotFoundException;
import java.util.List;

/** Read-only, per-file URI grants for user-generated exports. */
public final class ExportProvider extends ContentProvider {
    static final String AUTHORITY="org.psalmprax.bibleinmotion.r16.exports";
    static final String DIR="bim-shared";
    static boolean validName(String s){return s!=null && s.matches("[A-Za-z0-9][A-Za-z0-9._-]{0,95}") && !s.contains("..");}
    static Uri uri(String token,String name){return new Uri.Builder().scheme("content").authority(AUTHORITY).appendPath(token).appendPath(name).build();}
    static String mime(String n){
        if(n.endsWith(".json"))return "application/json";
        if(n.endsWith(".jpg"))return "image/jpeg";
        if(n.endsWith(".mp4"))return "video/mp4";
        if(n.endsWith(".webm"))return "video/webm";
        return "application/octet-stream";
    }
    private File resolve(Uri u)throws FileNotFoundException{
        List<String> s=u.getPathSegments();
        if(!"content".equals(u.getScheme())||!AUTHORITY.equals(u.getAuthority())||s.size()!=2||!s.get(0).matches("[a-f0-9-]{36}")||!validName(s.get(1)))throw new FileNotFoundException("Invalid export");
        try{
            File root=new File(getContext().getCacheDir(),DIR).getCanonicalFile();
            File f=new File(new File(root,s.get(0)),s.get(1)).getCanonicalFile();
            if(!f.getPath().startsWith(root.getPath()+File.separator)||!f.isFile())throw new FileNotFoundException("Export unavailable");
            return f;
        }catch(java.io.IOException e){throw new FileNotFoundException("Export unavailable");}
    }
    @Override public boolean onCreate(){return true;}
    @Override public String getType(Uri uri){try{return mime(resolve(uri).getName());}catch(FileNotFoundException e){return null;}}
    @Override public ParcelFileDescriptor openFile(Uri uri,String mode)throws FileNotFoundException{
        if(!"r".equals(mode))throw new FileNotFoundException("Read only");
        return ParcelFileDescriptor.open(resolve(uri),ParcelFileDescriptor.MODE_READ_ONLY);
    }
    @Override public Cursor query(Uri uri,String[] projection,String selection,String[] args,String sort){
        File f;try{f=resolve(uri);}catch(FileNotFoundException e){return null;}
        String[] cols=projection!=null?projection:new String[]{OpenableColumns.DISPLAY_NAME,OpenableColumns.SIZE};
        MatrixCursor c=new MatrixCursor(cols);Object[] row=new Object[cols.length];
        for(int i=0;i<cols.length;i++){if(OpenableColumns.DISPLAY_NAME.equals(cols[i]))row[i]=f.getName();else if(OpenableColumns.SIZE.equals(cols[i]))row[i]=f.length();}
        c.addRow(row);return c;
    }
    @Override public Uri insert(Uri u,ContentValues v){throw new UnsupportedOperationException();}
    @Override public int update(Uri u,ContentValues v,String s,String[] a){throw new UnsupportedOperationException();}
    @Override public int delete(Uri u,String s,String[] a){throw new UnsupportedOperationException();}
}
