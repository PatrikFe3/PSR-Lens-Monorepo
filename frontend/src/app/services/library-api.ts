import { Service } from '@angular/core';
import { HttpClient } from '@angular/common/http';
import { Injectable, inject } from '@angular/core';

export interface LibraryItem { name: string; file: string; url: string;}

@Service()
export class LibraryApi {
    private readonly http = inject(HttpClient);
    private readonly base = 'http://127.0.0.1:8000';

    list() { return this.http.get<LibraryItem[]>(`${this.base}/library`); }
    fileUrl(item:LibraryItem) {return`${this.base}${item.url}`; }
}
