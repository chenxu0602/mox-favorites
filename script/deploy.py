from src import favorites, favorites_factory, five_more
from moccasin.boa_tools import VyperContract
from moccasin.config import get_active_network

def deploy_favorites() -> VyperContract:
    # counter: VyperContract = Counter.deploy()
    # print("Starting count: ", counter.number())
    # counter.increment()
    # print("Ending count: ", counter.number())
    # return counter

    favorites_contract: VyperContract = favorites.deploy()
    start_num = favorites_contract.retrieve()
    print(f'Starting count: {start_num}')

    active_network = get_active_network()
    print(f'Network: {active_network}')

    # favorites_contract = favorites.at("0x62B774F950Bf0579afFd9ec12EEd01c0D23ac6c4")

    if active_network.has_explorer():
        result = active_network.moccasin_verify(favorites_contract)
        result.wait_for_verification()

    return favorites_contract


def deploy_factory(favorites_contract: VyperContract) -> VyperContract:
    factory_contract: VyperContract = favorites_factory.deploy(favorites_contract.address)
    factory_contract.create_favorites_contract()

    new_favorites_address: str = factory_contract.list_of_favorite_contracts(0)
    new_favorites_contract: VyperContract = favorites.at(new_favorites_address)
    print(f'New favorites contract stored value: {new_favorites_contract.retrieve()}')

    factory_contract.store_from_factory(0, 88)
    print(f'New favorites contract updated value: {new_favorites_contract.retrieve()}')


def deploy_five_more():
    five_more_contract: VyperContract = five_more.deploy()
    print(f'Five more contract: {five_more_contract.retrieve()}')
    five_more_contract.store(89)
    print(f'Five more contract: {five_more_contract.retrieve()}')


def moccasin_main() -> VyperContract:
    favorites_contract = deploy_favorites()
    deploy_factory(favorites_contract)
    deploy_five_more()
