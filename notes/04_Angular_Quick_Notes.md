# 04. Angular Directives & Async RxJS

> **Source Gist:** [`Angular 1`](https://gist.github.com/ubermachine/743bc31a84bab82e8ace0874009e7e2f)

---

## 1. Directives in Angular

**Directives** in Angular are instructions that tell Angular how to manipulate the DOM (Document Object Model). They are used to change the appearance, behavior, or structure of HTML elements.

### Types of Directives in Angular

1. **Component Directives:**
   * Components are directives with a template (`@Component`).
   * They are the most common type of directive in Angular (e.g., `<app-root>` in `AppComponent`).
2. **Structural Directives:**
   * Change the DOM layout by adding, removing, or repeating elements.
   * Examples: `*ngIf` (conditionally adds/removes an element), `*ngFor` (repeats an element for each item in a list). *(In Angular 17+, you can also use built-in `@if` and `@for` control flow syntax without importing `CommonModule`.)*
3. **Attribute Directives:**
   * Change the appearance or behavior of an existing element.
   * Examples: `[ngStyle]` (dynamically apply inline styles), `[ngClass]` (dynamically add/remove CSS classes).

---

## 2. How to Create a Custom Directive (`HighlightDirective`)

You can create your own attribute directive to attach custom behavior to elements.

### Step 1: Generate the directive
```bash
ng generate directive highlight
```

### Step 2: Implement `[appHighlight]` cleanly with `Renderer2` and `@HostListener`
```typescript
import { Directive, ElementRef, HostListener, Renderer2, inject, input } from '@angular/core';

@Directive({
  selector: '[appHighlight]',
  standalone: true,
})
export class HighlightDirective {
  private readonly el = inject(ElementRef<HTMLElement>);
  private readonly renderer = inject(Renderer2);

  readonly color = input<string>('yellow', { alias: 'appHighlight' });

  @HostListener('mouseenter')
  onMouseEnter(): void {
    this.renderer.setStyle(this.el.nativeElement, 'background-color', this.color() || 'yellow');
  }

  @HostListener('mouseleave')
  onMouseLeave(): void {
    this.renderer.removeStyle(this.el.nativeElement, 'background-color');
  }
}
```

```html
<!-- Usage in template -->
<p appHighlight="lightyellow">Hover over me to highlight!</p>
```

---

## 3. Promises vs. Observables in Angular

In Angular, **Observables** and **Promises** are used to handle asynchronous operations such as HTTP requests:
* **Use Promises** for simple, **one-time** async operations (e.g., a single HTTP request or `async/await` helper).
* **Use Observables** for **complex or continuous** async operations (e.g., real-time data, event streams, search boxes with `debounceTime` + `switchMap`, and cancellable requests).

```typescript
import { HttpClient } from '@angular/common/http';
import { inject } from '@angular/core';
import { Observable, firstValueFrom, switchMap, debounceTime } from 'rxjs';

export class DemoService {
  private readonly http = inject(HttpClient);

  // Promise: simple one-time call
  getUserOnce(id: number): Promise<unknown> {
    return firstValueFrom(this.http.get(`/api/users/${id}`));
  }

  // Observable: continuous/cancellable search stream
  searchUsers(term$: Observable<string>): Observable<unknown> {
    return term$.pipe(
      debounceTime(300),
      switchMap((q) => this.http.get(`/api/users?q=${q}`))
    );
  }
}
```

| Feature | Promise | Observable |
| :--- | :--- | :--- |
| **Execution** | Single value, eager (runs immediately) | Multiple values over time, lazy (runs on subscribe) |
| **Cancellation** | Not natively cancellable | `unsubscribe()` / `takeUntilDestroyed()` |
| **Operators** | `.then()` / `.catch()` / `async-await` | `map`, `filter`, `switchMap`, `mergeMap`, `debounceTime`, `forkJoin`, `combineLatest` |

---

## 4. Component Structure, Data Binding & Key Decorators

Every Angular component combines a **class** (logic), **template** (HTML), **styles** (CSS/SCSS), and **`@Component` metadata**.

* **4 Data Binding Modes:** Interpolation (`{{ title }}`), Property (`[src]="url"`), Event (`(click)="save()"`), Two-way (`[(ngModel)]="name"`, requires `FormsModule`).
* **Essential Decorators:**
  * **Class:** `@Component`, `@Directive`, `@Pipe`, `@Injectable`
  * **Property:** `@Input()`, `@Output()`, `@ViewChild()` (template/child component), `@ContentChild()` (projected `<ng-content>`)
  * **Method/Property Host:** `@HostListener`, `@HostBinding`
  * **DI Parameter:** `@Inject`, `@Self`, `@SkipSelf`, `@Optional`

```html
<!-- 4 Data Binding Modes -->
<h1>{{ title }}</h1>
<img [src]="avatarUrl" alt="Avatar" />
<input [(ngModel)]="username" />
<button (click)="save()">Save</button>
```

---

## 5. Angular Lifecycle Hooks (Execution Order)

1. **`ngOnChanges`** — runs before `ngOnInit` and whenever `@Input()` values change.
2. **`ngOnInit`** — runs once after first input initialization (ideal for initial data loading).
3. **`ngDoCheck`** — runs on every change detection cycle for custom check logic.
4. **`ngAfterContentInit`** — runs once after external `<ng-content>` is projected.
5. **`ngAfterContentChecked`** — runs after every check of projected content.
6. **`ngAfterViewInit`** — runs once after the component's view and child views initialize (safe for `@ViewChild` DOM access).
7. **`ngAfterViewChecked`** — runs after every check of the component's view and child views.
8. **`ngOnDestroy`** — runs just before destruction (unsubscribe observables, clear timers).

```typescript
export class LifecycleComponent implements
  OnChanges, OnInit, DoCheck, AfterContentInit, AfterContentChecked,
  AfterViewInit, AfterViewChecked, OnDestroy {
  @Input() data = '';

  ngOnChanges(changes: SimpleChanges) { console.log('1. ngOnChanges', changes); }
  ngOnInit() { console.log('2. ngOnInit'); }
  ngDoCheck() { console.log('3. ngDoCheck'); }
  ngAfterContentInit() { console.log('4. ngAfterContentInit'); }
  ngAfterContentChecked() { console.log('5. ngAfterContentChecked'); }
  ngAfterViewInit() { console.log('6. ngAfterViewInit'); }
  ngAfterViewChecked() { console.log('7. ngAfterViewChecked'); }
  ngOnDestroy() { console.log('8. ngOnDestroy (cleanup)'); }
}
```

---

## 6. Component Communication

* **Parent → Child:** `@Input()` (or signal `input()`).
* **Child → Parent:** `@Output()` + `EventEmitter` (or `output()`).
* **Sibling / Unrelated Components:** Shared `@Injectable({ providedIn: 'root' })` service exposing a `BehaviorSubject` (`asObservable()`) or Angular `signal()`.

```typescript
// Parent <-> Child (@Input & @Output)
@Component({
  selector: 'app-child',
  standalone: true,
  template: `
    <p>{{ message() }}</p>
    <button (click)="reply.emit('Ack from child')">Reply</button>
  `,
})
export class ChildComponent {
  readonly message = input<string>('');
  readonly reply = output<string>();
}

// Sibling communication via SharedService
@Injectable({ providedIn: 'root' })
export class SharedService {
  private readonly messageSource = new BehaviorSubject<string>('Initial');
  readonly currentMessage$ = this.messageSource.asObservable();

  updateMessage(msg: string): void {
    this.messageSource.next(msg);
  }
}
```

---

## 7. `<ng-content>`, `<ng-template>` & `<ng-container>`

* **`<ng-content>` (Content Projection / Transclusion):** Inserts parent-provided HTML into a child component, including multi-slot projection with `select="[card-body]"`.
* **`<ng-template>`:** Defines an inert template block that is **not rendered** until referenced (`*ngIf` `else`, `ngTemplateOutlet`).
* **`<ng-container>`:** Logical grouping wrapper that adds **zero extra DOM elements**.

```html
<!-- Multi-slot content projection -->
<div class="card">
  <h3><ng-content select="[card-title]"></ng-content></h3>
  <div><ng-content select="[card-body]"></ng-content></div>
</div>

<!-- ng-container + ng-template without extra DOM wrapper -->
<ng-container *ngIf="isReady; else loadingTpl">
  <p>Loaded!</p>
</ng-container>
<ng-template #loadingTpl><p>Loading...</p></ng-template>
```

---

## 8. Forms, Custom Pipes, Lazy Loading, Guards & Interceptors

* **Template-Driven vs. Reactive Forms:**
  * **Template-Driven (`FormsModule` + `ngModel`):** Logic and validation live in HTML; good for simple forms.
  * **Reactive (`ReactiveFormsModule` + `FormGroup` / `FormControl` / `Validators`):** Defined and tested in TypeScript; best for complex, dynamic forms.
* **Custom Pipe:** Implement `PipeTransform` (`@Pipe({ name: 'reverseText', standalone: true })`).
* **Lazy Loading:** Load route modules/components on demand (`loadChildren` / `loadComponent`) to shrink the initial bundle.
* **Route Guards & HTTP Interceptors:** Guards (`CanActivateFn`) protect routes; functional Interceptors (`HttpInterceptorFn`) attach auth headers (`Authorization: Bearer <token>`) and handle global HTTP errors.

```typescript
// 1. Reactive Form in TypeScript
export class LoginComponent {
  readonly form = new FormGroup({
    username: new FormControl('', [Validators.required, Validators.minLength(3)]),
  });

  onSubmit(): void {
    if (this.form.valid) console.log(this.form.value);
  }
}

// 2. Custom Pipe: {{ 'Angular' | reverseText }} -> ralugnA
@Pipe({ name: 'reverseText', standalone: true })
export class ReverseTextPipe implements PipeTransform {
  transform(value: string): string {
    return value.split('').reverse().join('');
  }
}

// 3. Lazy Loading + Functional Guard & Interceptor
export const routes: Routes = [
  {
    path: 'dashboard',
    canActivate: [() => inject(AuthService).isLoggedIn() || inject(Router).createUrlTree(['/login'])],
    loadComponent: () => import('./dashboard.component').then((m) => m.DashboardComponent),
  },
];

export const authInterceptor: HttpInterceptorFn = (req, next) => {
  const token = localStorage.getItem('token');
  return token
    ? next(req.clone({ setHeaders: { Authorization: `Bearer ${token}` } }))
    : next(req);
};
```

---

## 9. `NgZone`, Change Detection (`OnPush`), RxJS `Subject` & `forkJoin`

* **Change Detection & `NgZone`:**
  * `ChangeDetectionStrategy.Default` checks the component tree after async events tracked by `Zone.js`.
  * `ChangeDetectionStrategy.OnPush` checks only when `@Input()` references change, a local DOM event fires, an `async` pipe / Signal emits, or `ChangeDetectorRef.detectChanges()` is called.
  * Use `ngZone.runOutsideAngular(...)` for high-frequency timers/animations so they don't trigger unnecessary Angular checks, and `ngZone.run(...)` to re-enter when UI needs updating.
* **`Observable` vs. `Subject`:** Standard `Observable` is typically unicast/cold (starts per subscriber); `Subject` is multicast/hot and can both emit (`.next()`) and be subscribed to by multiple listeners.
* **Concurrent API Calls:** `forkJoin({ users, orders })` waits for all observables to complete in parallel; `combineLatest([a$, b$])` re-emits whenever any source emits after all have emitted once.
* **Angular vs. AngularJS:** AngularJS (1.x) was JavaScript + `$scope`/two-way digest cycles; modern Angular (2+) is TypeScript-based with components, hierarchical DI, RxJS, Signals, and AOT compilation.

```typescript
// 1. OnPush + NgZone + manual ChangeDetectorRef
@Component({
  selector: 'app-perf',
  standalone: true,
  changeDetection: ChangeDetectionStrategy.OnPush,
  template: `<p>{{ status }}</p>`,
})
export class PerfComponent implements OnInit {
  private readonly ngZone = inject(NgZone);
  private readonly cdr = inject(ChangeDetectorRef);
  status = 'Idle';

  ngOnInit(): void {
    this.ngZone.runOutsideAngular(() => {
      setTimeout(() => {
        this.status = 'Done';
        this.ngZone.run(() => this.cdr.detectChanges());
      }, 1000);
    });
  }
}

// 2. Concurrent API calls: forkJoin (once all complete) vs combineLatest (on any update)
forkJoin({
  users: this.http.get('/api/users'),
  orders: this.http.get('/api/orders'),
}).subscribe(({ users, orders }) => console.log(users, orders));
```
