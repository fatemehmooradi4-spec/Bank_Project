class BankAccount:
    def __init__(self, owner: str, balance: float = 0.0):
        self.owner = owner
        self._balance = 0.0
        self._is_active = True
        self._transactions = []
        self.balance = balance

    @property
    def balance(self) -> float:
        return self._balance

    @balance.setter
    def balance(self, value: float):
        if not self._is_active:
            raise ValueError("Hesab masdood ast va dastresi be mojoodi vojood nadarad.")
        if value < 0:
            raise ValueError("Mojoodi nemitavanad manfi bashad.")
        self._balance = float(value)

    def deposit(self, amount: float):
        if not self._is_active:
            raise ValueError("Hesab masdood ast va emkane variz nist.")
        if amount <= 0:
            raise ValueError("Mablaghe variz bayad mosbat bashad.")
        self._balance += amount
        self._transactions.append(f"+{amount}")

    def withdraw(self, amount: float):
        if not self._is_active:
            raise ValueError("Hesab masdood ast va emkane bardasht nist.")
        if amount <= 0:
            raise ValueError("Mablaghe bardasht bayad mosbat bashad.")
        if amount > self._balance:
            raise ValueError("Mojoodi kafi nist.")
        self._balance -= amount
        self._transactions.append(f"-{amount}")

    @property
    def history(self) -> list:
        return self._transactions.copy()

    def __len__(self) -> int:
        return len(self._transactions)

    def __getitem__(self, index: int) -> str:
        return self._transactions[index]

    def __str__(self) -> str:
        vaziat = "Faal" if self._is_active else "Masdood"
        return f"Hesabe {self.owner} | Mojoodi: {self._balance:,.0f} Toman | Vaziat: {vaziat}"

    def __repr__(self) -> str:
        return f"BankAccount(owner='{self.owner}', balance={self._balance}, active={self._is_active})"

    def __eq__(self, other) -> bool:
        if isinstance(other, BankAccount):
            return self._balance == other._balance
        return False

    def __lt__(self, other) -> bool:
        if isinstance(other, BankAccount):
            return self._balance < other._balance
        return False

    def __add__(self, other):
        if isinstance(other, BankAccount):
            new_owner = f"{self.owner} & {other.owner}"
            new_balance = self._balance + other._balance
            return BankAccount(owner=new_owner, balance=new_balance)
        raise TypeError("Faghat do hesabe banki ra mitavan jam kard.")

    def __iadd__(self, amount: float):
        self.deposit(amount)
        return self

    def close_account(self):
        self._is_active = False

    def reopen_account(self):
        self._is_active = True

    def __float__(self) -> float:
        return float(self._balance)

    def __bool__(self) -> bool:
        return self._is_active and (self._balance > 0)


def select_account_dialog(accounts: list) -> int:
    print("\n--- Liste Hesab-ha ---")
    for idx, acc in enumerate(accounts):
        print(f"[{idx + 1}] {acc}")
    while True:
        try:
            choice = int(input("Shomare hesab ra entekhab konid: "))
            if 1 <= choice <= len(accounts):
                return choice - 1
            print("Shomare hesab dar list vojood nadarad.")
        except ValueError:
            print("Lotfan yek adad vared konid.")


def main():
    print("=== Be System Modiriat Hesab Banki Khosh Amadid ===")
    accounts = []

    while True:
        try:
            name = input("Lotfan name sahebe avalin hesab ra vared konid: ").strip()
            if not name:
                print("Name nemitavanad khali bashad.")
                continue
            bal = float(input("Mojoodie avaliye ra vared konid (Toman): "))
            first_acc = BankAccount(name, bal)
            accounts.append(first_acc)
            current_idx = 0
            print(f"\n[OK] Hesab sakhte shod va entekhab gardid:\n-> {accounts[current_idx]}\n")
            break
        except ValueError as e:
            print(f"[Khata] {e}\n")

    while True:
        account = accounts[current_idx]
        print(f"\n>>> HESABE JARI ENTEKHAB SHODE: [{current_idx + 1}] {account}")
        print("---------------- MENU ----------------")
        print("1. Variz pool (Deposit)")
        print("2. Bardasht pool (Withdraw)")
        print("3. Variz ba amalgare += (iadd)")
        print("4. Moshahadeh ettelaat kamel (__str__ va __repr__)")
        print("5. Moshahadeh tarikhche tarakoneshha (Safe Copy)")
        print("6. Moshahadeh tedad tarakoneshha (len) va dastresi ba index []")
        print("7. Bastane hesab (Close Account)")
        print("8. Faal sazie mojadade hesab (Reopen Account)")
        print("9. Sakhte hesabe jadid")
        print("10. Avaz kardane hesabe jari (Entekhab az list)")
        print("11. Moghayese va Edghame do hesab (==, <, >, +)")
        print("12. Tabdile mojoodi be float: print(float(account))")
        print("13. Arzyabie hesab dar sharte if (bool)")
        print("0. Khorooj az barname")
        print("--------------------------------------")

        choice = input("Lotfan shomare gozine ra entekhab konid: ").strip()

        if choice == "1":
            try:
                mablagh = float(input("Mablaghe variz ra vared konid: "))
                account.deposit(mablagh)
                print(f"[Movafagh] Variz shod. Mojoodie jadid: {account.balance:,.0f}")
            except ValueError as e:
                print(f"[Khata] {e}")

        elif choice == "2":
            try:
                mablagh = float(input("Mablaghe bardasht ra vared konid: "))
                account.withdraw(mablagh)
                print(f"[Movafagh] Bardasht shod. Mojoodie jadid: {account.balance:,.0f}")
            except ValueError as e:
                print(f"[Khata] {e}")

        elif choice == "3":
            try:
                mablagh = float(input("Mablaghe variz ba += ra vared konid: "))
                account += mablagh
                print(f"[Movafagh] Amalgare += ejra shod. Mojoodie jadid: {account.balance:,.0f}")
            except ValueError as e:
                print(f"[Khata] {e}")

        elif choice == "4":
            print(f"Namayeshe karbar (__str__): {account}")
            print(f"Namayeshe fani (__repr__):  {repr(account)}")

        elif choice == "5":
            print(f"Tarikhcheye tarakoneshha (Copy): {account.history}")

        elif choice == "6":
            tedad = len(account)
            print(f"Tedad kole tarakoneshha ba len(): {tedad}")
            if tedad > 0:
                try:
                    idx = int(input(f"Yek index az 0 ta {tedad - 1} entekhab konid: "))
                    print(f"Tarakoneshe index {idx}: {account[idx]}")
                except (IndexError, ValueError) as e:
                    print(f"[Khata] Index namotabar ast: {e}")
            else:
                print("Hanooz tarakoneshi sabt nashode ast.")

        elif choice == "7":
            account.close_account()
            print(f"[OK] Hesabe {account.owner} masdood shod.")

        elif choice == "8":
            account.reopen_account()
            print(f"[OK] Hesabe {account.owner} mojadadan faal shod.")

        elif choice == "9":
            try:
                name = input("Name sahebe hesab: ").strip()
                if not name:
                    print("Name nemitavanad khali bashad.")
                    continue
                bal = float(input("Mojoodie avaliye: "))
                new_acc = BankAccount(name, bal)
                accounts.append(new_acc)
                print(f"[OK] Hesabe jadid sakhte shod: {new_acc}")
                sw = input("Aya mikhahid in hesab be onvane hesabe jari entekhab shavad? (y/n): ").strip().lower()
                if sw == 'y':
                    current_idx = len(accounts) - 1
            except ValueError as e:
                print(f"[Khata] {e}")

        elif choice == "10":
            current_idx = select_account_dialog(accounts)
            print(f"[OK] Hesabe jari taghir kard be:\n-> {accounts[current_idx]}")

        elif choice == "11":
            if len(accounts) < 2:
                print("[Rahnamayi] Baraye moghayese bayad hadeaghal 2 hesab dashte bashid. Ebteda az gozineye 9 hesabe jadid besazid.")
                continue
            
            print("\nHesabe aval ra entekhab konid:")
            idx1 = select_account_dialog(accounts)
            print("Hesabe dovom ra entekhab konid:")
            idx2 = select_account_dialog(accounts)

            a1, a2 = accounts[idx1], accounts[idx2]
            print(f"\n--- Natayeje Moghayese ---")
            print(f"[{a1.owner}] == [{a2.owner}] : {a1 == a2}")
            print(f"[{a1.owner}] <  [{a2.owner}] : {a1 < a2}")
            print(f"[{a1.owner}] >  [{a2.owner}] : {a1 > a2}")

            do_merge = input("\nAya mikhahid in do hesab ba amalgare + edgham va hesabe jadid sakhte shavad? (y/n): ").strip().lower()
            if do_merge == 'y':
                merged_acc = a1 + a2
                accounts.append(merged_acc)
                print(f"[OK] Hesabe jadid sakhte shod va be list ezafe gardid: {merged_acc}")

        elif choice == "12":
            print("\n--- Dastoore Soorate Proje: print(float(account)) ---")
            print(float(account))

        elif choice == "13":
            print("\n--- Teste arzyabi dar shart (bool) ---")
            if account:
                print("Shart bargharar shod (True): Hesab faal va daraye mojoodi ast.")
            else:
                print("Shart bargharar nashod (False): Hesab masdood ya bedoone mojoodi ast.")

        elif choice == "0":
            print("Khoda negahdar!")
            break

        else:
            print("[Khata] Gozineye entekhabi namotabar ast.")


if __name__ == "__main__":
    main()
