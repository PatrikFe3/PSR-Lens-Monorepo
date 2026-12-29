import { Service, computed, effect, inject, signal } from '@angular/core';
import Keycloak from 'keycloak-js';
import { KEYCLOAK_EVENT_SIGNAL, KeycloakEventType, ReadyArgs, typeEventArgs } from 'keycloak-angular';

@Service()
export class AuthService {
    private readonly keycloak = inject(Keycloak);
    private readonly kcEvent = inject(KEYCLOAK_EVENT_SIGNAL);

    private readonly _authenticated = signal(false);
    readonly authenticated = this._authenticated.asReadonly();      // zvonku sa dá iba čítať
    readonly username = computed(() =>
        this._authenticated() ? this.keycloak.tokenParsed?.['preferred_username'] ?? '' : '');

    constructor() {
        effect(() => {
            const e = this.kcEvent();
            if (e.type === KeycloakEventType.Ready) this._authenticated.set(typeEventArgs<ReadyArgs>(e.args));
            if (e.type === KeycloakEventType.AuthSuccess) this._authenticated.set(true);
            if (e.type === KeycloakEventType.AuthLogout) this._authenticated.set(false);
        });
    }

    login(returnTo = window.location.href) { 
        return this.keycloak.login({ redirectUri: returnTo }); 
    }
    register(returnTo = window.location.href) { 
        return this.keycloak.register({ redirectUri: returnTo }); 
    }
    logout() { 
        return this.keycloak.logout({ redirectUri: `${window.location.origin}/studio` }); 
    }
}
