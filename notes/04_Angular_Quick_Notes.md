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

* **What is an Angular Component?** The fundamental UI building block of an Angular app, combining four parts: a TypeScript **class** (logic), an HTML **template** (view), **styles** (CSS/SCSS), and **`@Component` metadata** (selector, template, imports).
* **What is Data Binding?** How Angular synchronizes data between the component class and HTML template: Interpolation (`{{ title }}`), Property (`[src]="url"`), Event (`(click)="save()"`), and Two-way (`[(ngModel)]="name"`, requires `FormsModule`).
* **What are Angular Decorators?** TypeScript metadata markers (`@...`) that tell Angular how to process classes, properties, methods, and constructor parameters:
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

**Lifecycle hooks** are callback methods Angular invokes at key stages of a component's creation, change detection, content/view projection, and destruction:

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

* **What is `<ng-content>` (Content Projection / Transclusion)?** A placeholder element that lets a parent pass custom HTML or child components directly into a reusable component's template (supporting multi-slot projection with `select="[card-body]"`).
* **What is `<ng-template>` vs. `<ng-container>`?** **`<ng-template>`** defines a lazy template block that is **not rendered** into the DOM until explicitly activated (`*ngIf` `else`, `ngTemplateOutlet`). **`<ng-container>`** is a logical grouping wrapper (used with structural directives) that renders its contents immediately without adding an extra wrapper node to the DOM.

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

* **What are Template-Driven vs. Reactive Forms?**
  * **Template-Driven Forms (`FormsModule` + `ngModel`):** Form controls and validations live in HTML directives; simple and good for small forms.
  * **Reactive Forms (`ReactiveFormsModule` + `FormGroup` / `FormControl` / `Validators`):** Form model and validation are defined explicitly in TypeScript; scalable and testable for complex forms.
* **What is a Pipe in Angular?** A template transform operator (`|`) that formats display values (`uppercase`, `date`, `currency`, or custom classes implementing `PipeTransform`).
* **What is Lazy Loading?** Loading feature routes or standalone components on demand (`loadChildren` / `loadComponent`) only when the user navigates to them—shrinking the initial bundle size.
* **What are Route Guards & HTTP Interceptors?** **Route Guards** (`CanActivateFn`) run before navigation to allow or block route access (e.g., auth checks); **HTTP Interceptors** (`HttpInterceptorFn`) inspect or modify every outgoing HTTP request/response globally (e.g., attaching `Authorization: Bearer` headers).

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

* **What is `NgZone` & Change Detection?** **Change detection** is how Angular keeps the DOM in sync with component state. **`NgZone`** wraps `Zone.js` to track async browser events (`setTimeout`, HTTP, DOM events) and trigger change detection automatically—using `ngZone.runOutsideAngular()` skips unnecessary checks for heavy timers/animations, and `ngZone.run()` re-enters Angular when the UI should update.
* **What is `Default` vs. `OnPush` & `ChangeDetectorRef`?** **`Default`** checks the whole component tree after async events; **`OnPush`** only checks when `@Input()` references change, a local DOM event fires, an `async` pipe / Signal updates, or **`ChangeDetectorRef.detectChanges()`** is called manually.
* **What is an `Observable` vs. a `Subject`?** A standard **`Observable`** is typically unicast/cold (starts fresh per subscriber); a **`Subject`** is multicast/hot and acts as both Observable and Observer (you can subscribe to it and push values manually via `.next()`).
* **What is `forkJoin` vs. `combineLatest`?** **`forkJoin`** runs multiple Observables in parallel and emits once when *all* complete (ideal for independent API calls); **`combineLatest`** re-emits the latest array/tuple whenever *any* source Observable emits after all have emitted once.
* **What is Angular vs. AngularJS?** AngularJS (1.x) was JavaScript-based using `$scope` and digest cycles; modern Angular (2+) is TypeScript-based with component trees, hierarchical DI, RxJS, Signals, and AOT compilation.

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
