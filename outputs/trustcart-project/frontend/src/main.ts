import { Component, OnInit, inject } from '@angular/core';
import { bootstrapApplication } from '@angular/platform-browser';
import { CommonModule } from '@angular/common';
import { HttpClient, provideHttpClient } from '@angular/common/http';

interface Review { id:number; product_name:string; author_name:string; rating:number; title:string; body:string; risk_score:number; risk_reasons:string[]; status:string; }
@Component({selector:'app-root',standalone:true,imports:[CommonModule],template:`
<main><header><div><span class="eyebrow">REVIEW INTEGRITY INTELLIGENCE</span><h1>TrustCart</h1></div><button (click)="load()">Refresh data</button></header>
<section class="metrics" *ngIf="dashboard"><article><b>{{dashboard.total_reviews}}</b><span>Reviews monitored</span></article><article class="danger"><b>{{dashboard.flagged_reviews}}</b><span>Flagged for review</span></article><article><b>{{dashboard.flag_rate}}%</b><span>Flag rate</span></article><article><b>{{dashboard.avg_risk | number:'1.0-2'}}</b><span>Average risk score</span></article></section>
<section><div class="section-title"><div><span class="eyebrow">HUMAN-IN-THE-LOOP</span><h2>Moderation queue</h2></div><small>Scores are advisory, not automatic enforcement.</small></div>
<article class="review" *ngFor="let r of reviews"><div class="score" [class.high]="r.risk_score >= .4">{{r.risk_score | percent}}</div><div class="copy"><strong>{{r.title}}</strong><p>{{r.body}}</p><small>{{r.product_name}} · by {{r.author_name}} · {{r.rating}}/5</small><div class="reasons"><span *ngFor="let reason of r.risk_reasons">{{reason}}</span></div></div><div class="actions"><span>{{r.status}}</span><button (click)="moderate(r,'APPROVED')">Approve</button><button class="reject" (click)="moderate(r,'REJECTED')">Reject</button></div></article></section></main>`})
class AppComponent implements OnInit {
  private http=inject(HttpClient); dashboard:any; reviews:Review[]=[];
  ngOnInit(){this.load()}
  load(){this.http.get<any>('/api/reviews/dashboard/').subscribe({next:d=>{this.dashboard=d;this.reviews=d.high_risk},error:()=>console.warn('Sign in via API first')})}
  moderate(r:Review,status:string){this.http.post<Review>(`/api/reviews/${r.id}/moderate/`,{status}).subscribe(()=>this.load())}
}
bootstrapApplication(AppComponent,{providers:[provideHttpClient()]});
